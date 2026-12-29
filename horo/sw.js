/* お客さん用ほろめぐり。電波がなくても開けるようにする。お店用（../sw.js）のキャッシュには触らない */
const CACHE = "horo-v2";
const CORE = ["./", "manifest.webmanifest", "brands.json", "../qrcode.js", "../icon.svg", "../icon-192.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("horo-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  /* お店から届く記録の通信には触らない。控えるのは自分のファイルと、書体・部品だけ */
  const u = new URL(e.request.url); if (u.origin !== location.origin && !["fonts.googleapis.com", "fonts.gstatic.com", "www.gstatic.com"].includes(u.hostname)) return;
  const page = e.request.mode === "navigate", key = page ? "./" : e.request;
  const put = res => { if (res && (res.ok || res.type === "opaque")) { const cp = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(key, cp))); } return res; };
  /* 画面は新しい版を先に取りにいき、つながらないときだけ控えを使う */
  if (page) { e.respondWith(fetch(e.request).then(put).catch(() => caches.match("./"))); return; }
  e.respondWith(caches.open(CACHE).then(c => c.match(key)).then(hit => { const net = fetch(e.request).then(put); if (hit) { net.catch(() => {}); return hit; } return net; }));
});
