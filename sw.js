// Opens without internet: pages come fresh when online, and from the saved copy when not
const CACHE = 'timetable-v1';
const FILES = ['./', 'lib/supabase.js', 'lib/lucide.min.js', 'manifest.webmanifest', 'icons/icon-192.png'];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); });
// Only this page's own old copies are cleared; other pages on the same address keep theirs
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('timetable-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
    const r = e.request, u = new URL(r.url);
    if (r.method !== 'GET' || /supabase\.co$/.test(u.hostname)) return; // sign-in and saved data are never kept here
    e.respondWith(fetch(r, u.origin === location.origin ? { cache: 'no-cache' } : undefined).then(res => {
        if (res && (res.ok || res.type === 'opaque')) { const c = res.clone(); caches.open(CACHE).then(x => x.put(r, c)); }
        return res;
    }).catch(() => caches.open(CACHE).then(c => c.match(r, { ignoreSearch: r.mode === 'navigate' }).then(m => m || (r.mode === 'navigate' ? c.match('./') : Response.error())))));
});
