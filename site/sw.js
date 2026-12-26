/* GATE 2027 prep: offline support.
   Network first (so you always get the newest page when online); every page, script and data file you open is kept
   and served when you are offline. The question bank and the shell are fetched ahead of time so practice works offline. */
var CACHE = 'gate27-v1';
var SHELL = ['./', 'index.html', 'assets/style.css', 'assets/site.js', 'assets/bank.js', 'data/bank.json', 'data/types.json', 'data/daily.json',
  'data/topics.json', 'data/search.json', 'practice/index.html', 'practice/question-bank.html', 'practice/mock-test.html', 'practice/review.html'];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(SHELL.map(function (u) { return c.add(u).catch(function () { }); }));
  }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(fetch(r).then(function (res) {
    if (res && res.ok) { var copy = res.clone(); caches.open(CACHE).then(function (c) { c.put(r, copy); }); }
    return res;
  }).catch(function () {
    return caches.match(r, { ignoreSearch: true }).then(function (m) { return m || (r.mode === 'navigate' ? caches.match('index.html') : Response.error()); });
  }));
});
