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

// A notification has arrived: it carries no words, so ask your own account what is coming up
self.addEventListener('push', e => e.waitUntil((async () => {
    const box = await caches.open('ttdevice'), kept = await box.match('device'), me = kept ? await kept.json() : {};
    const show = (title, body, tag) => self.registration.showNotification(title, { body, tag, icon: 'icons/icon-192.png', badge: 'icons/badge.png', lang: 'en' });
    (await self.clients.matchAll({ type: 'window', includeUncontrolled: true })).forEach(c => c.postMessage('push-arrived'));
    let items = null;
    try { items = await (await fetch(me.api, { method: 'POST', headers: { apikey: me.key, 'content-type': 'application/json' }, body: JSON.stringify({ id: me.id }) })).json(); } catch (x) {}
    // A test shows its sample, whatever else is due
    if (Date.now() - (me.testAt || 0) < 120000) {
        await box.put('device', new Response(JSON.stringify({ ...me, testAt: 0 })));
        return show(me.sample || 'Notifications are working', me.sample ? 'Starts in 15 minutes (this is only a test)' : 'You will be told 15 minutes before each event.', 'test' + Date.now());
    }
    if (!Array.isArray(items)) return show('Something is coming up', 'Open your timetable to see it.', 'soon');
    const shown = me.shown || [], fresh = items.filter(([at, words]) => !shown.includes(Date.parse(at) + words));
    if (!items.length) return show('Notifications are working', 'You will be told 15 minutes before each event.', 'test');
    // One the open page has shown already is only replaced, quietly
    for (const [at, words] of fresh.length ? fresh : items) {
        const left = Math.round((Date.parse(at) + 900000 - Date.now()) / 60000);
        await show(words, left > 1 ? `Starts in ${left} minutes` : 'Starting now', Date.parse(at) + words);
    }
    await box.put('device', new Response(JSON.stringify({ ...me, shown: [...shown, ...fresh.map(([at, words]) => Date.parse(at) + words)].slice(-30) })));
})()));
self.addEventListener('notificationclick', e => {
    e.notification.close();
    e.waitUntil(self.clients.matchAll({ type: 'window' }).then(all => { const c = all.find(x => new URL(x.url).pathname === new URL('./', self.location).pathname); return c ? c.focus() : self.clients.openWindow('./'); }));
});
