/* Service worker: офлайн-кэш приложения «Капитал». Версия кэша берётся из APP_VER (меняйте при каждом выпуске). */
const VER='3.13.0';
const CACHE='kapital-copy-'+VER;
const FILES=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/icon-maskable-512.png','icons/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('kapital-copy-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin||u.searchParams.has('nocache'))return;           // запросы курсов НБ РК/ЦБ РФ идут напрямую в сеть
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>{
    const net=fetch(r).then(res=>{if(res&&res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res}).catch(()=>null);
    if(hit){e.waitUntil(net);return hit}                            // сначала кэш, обновление в фоне
    return net.then(res=>res||(r.mode==='navigate'?caches.match('index.html'):Response.error()));
  }));
});
