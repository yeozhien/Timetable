// Opens without internet: fresh when online, the saved copy when not
const CACHE = 'mumpage-v1';
const FILES = ['./', 'manifest.webmanifest', 'icon-192.png', 'lamb-free.webp', 'lamb-lesson.webp', 'lamb-meeting.webp', 'lamb-lunch.webp'];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('mumpage-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
    const r = e.request, u = new URL(r.url);
    if (r.method !== 'GET' || /supabase\.co$/.test(u.hostname)) return; // her data is never kept here
    e.respondWith(fetch(r, u.origin === location.origin ? { cache: 'no-cache' } : undefined).then(res => {
        if (res && (res.ok || res.type === 'opaque')) { const c = res.clone(); caches.open(CACHE).then(x => x.put(r, c)); }
        return res;
    }).catch(() => caches.open(CACHE).then(c => c.match(r, { ignoreSearch: r.mode === 'navigate' }).then(m => m || (r.mode === 'navigate' ? c.match('./') : Response.error())))));
});
