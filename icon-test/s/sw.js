/* 電波がなくても使えるように、アプリのファイルを端末に保存する。
   ・index.html は、読み込むファイルを「app.js?v=中身から作った番号」の形で書いている（tools/ver.js が付ける）。
   ・開くたびに新しい index.html を確かめ、変わったファイルを全部そろえてから、まとめて入れ替える。画面とデータの版が、ばらばらにならない。
   ・前の版のファイルも、次の更新まで残す。通信が遅くて前の版で開いている途中に、新しい版がそろっても、読み込み中のファイルが消えないように。
   ・3秒でそろわなければ、保存してある版で開く。続きは裏で取り、次に開いたときに新しくなる。 */
const PAGE = self.registration.scope, NAME = new URL(PAGE).pathname.replace(/\W/g, '') + '-cache-', CACHE = NAME + '1', WAIT = 3000;   // 保存の名前は、住所から作る（(住所の名前)-cache-1）

const hash = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 10);

async function update(){
  const res = await fetch(PAGE, { cache: 'no-cache' }); if(!res.ok) throw new Error('index.html ' + res.status);
  const html = await res.text(), c = await caches.open(CACHE), m0 = await c.match(PAGE), old = m0 ? await m0.text() : '';
  if(old === html) return;
  const list = t => [...t.matchAll(/(?:src|href)="([\w./-]+\?v=([0-9a-f]{10}))"/g)].map(m => [new URL(m[1], PAGE).href, m[2]]), files = list(html); if(!files.length) throw new Error('ファイルの一覧がない');
  await Promise.all(files.map(async ([url, v]) => {
    if(await c.match(url)) return;
    const r = await fetch(url, { cache: 'no-cache' }); if(!r.ok || await hash(await r.clone().arrayBuffer()) !== v) throw new Error('まだ新しい版がそろっていない: ' + url);
    await c.put(url, r);
  }));
  await c.put(PAGE, new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } }));
  const keep = new Set([PAGE, ...[...files, ...list(old)].map(f => f[0])]); for(const k of await c.keys()) if(!keep.has(k.url)) await c.delete(k);
}
let busy = null;                                         // 同時に2つ動かさない
const once = () => busy || (busy = update().finally(() => busy = null));

self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(once()); });
// 同じドメインのほかのアプリの保存は消さない。自分の古い保存だけを消す
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(l => Promise.all(l.filter(k => k.startsWith(NAME) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));

self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url); if(q.method !== 'GET' || !u.href.startsWith(PAGE)) return;
  if(q.mode === 'navigate'){
    if(![PAGE, PAGE + 'index.html'].includes(u.origin + u.pathname)) return;
    const up = once().catch(() => {}); e.waitUntil(up);
    e.respondWith(Promise.race([up, new Promise(r => setTimeout(r, WAIT))]).then(() => caches.open(CACHE)).then(c => c.match(PAGE)).then(r => r || fetch(q)));
  } else if(u.searchParams.has('v')) e.respondWith(caches.open(CACHE).then(c => c.match(q.url)).then(r => r || fetch(q)));
});
