'use strict';
// Halal & Essentials image fix release 1: built-in assets are cached, personal photos stay in IndexedDB.
// Existing shopping-list keys and repository-specific caches are preserved.
const CACHE_NAME = 'kirana-v1';
const BASE = new URL('./', self.registration.scope);
// CacheStorage is origin-wide; namespace by repository folder.
const CACHE_KEY = CACHE_NAME + ':' + BASE.pathname + ':image-fix-1';
const SHELL = BASE.href;
const INDEX = new URL('./index.html', BASE).href;
const MANIFEST = new URL('./manifest.json', BASE).href;
const WORKER = new URL('./sw.js', BASE).href;
const FILES = [SHELL, MANIFEST, WORKER];
function valid(response, key) {
  if (!response || !response.ok || response.type === 'opaque') return false;
  const mime = response.headers.get('content-type') || '';
  if (response.url) {
    const actual = new URL(response.url);
    if (actual.origin !== BASE.origin) return false;
    if (key === SHELL && actual.pathname !== BASE.pathname && actual.pathname !== new URL(INDEX).pathname) return false;
    if (key !== SHELL && actual.pathname !== new URL(key).pathname) return false;
  }
  return key === SHELL ? mime.includes('text/html')
    : key === MANIFEST ? /json/i.test(mime)
    : /javascript|ecmascript/i.test(mime);
}
async function seed() {
  // Fetch all three before writing; do not replace a working cache with an incomplete download.
  const responses = await Promise.all(FILES.map(async url => {
    const response = await fetch(url,{cache:'reload',credentials:'same-origin'});
    if (!valid(response,url)) throw Error('Offline preparation failed: '+url);
    return response;
  }));
  const cache = await caches.open(CACHE_KEY);
  await Promise.all(responses.map((r,i)=>cache.put(FILES[i],r)));
}
self.addEventListener('install', event => event.waitUntil(seed().then(()=>self.skipWaiting())));
self.addEventListener('activate', event => event.waitUntil(self.clients.claim()));
async function allReady(){
  const cache=await caches.open(CACHE_KEY);
  return (await Promise.all(FILES.map(url=>cache.match(url)))).every(Boolean);
}
self.addEventListener('message', event=>{
  if(['KIRANA_STATUS','KIRANA_PREPARE'].includes(event.data?.type) && event.ports[0]){
    const work=event.data.type==='KIRANA_PREPARE' ? seed().then(allReady) : allReady();
    event.waitUntil(work.then(ready=>event.ports[0].postMessage({ready})).catch(()=>event.ports[0].postMessage({ready:false})));
  }
});
async function networkFirst(request,key){
  const cache=await caches.open(CACHE_KEY);
  const cached=await cache.match(key);
  if(cached && self.navigator.onLine===false)return cached;
  const abort=new AbortController();
  // A weak connection should not trap a user on a blank screen.
  const timeout=cached?setTimeout(()=>abort.abort(),3500):null;
  try{
    const result=await fetch(request,{cache:'no-cache',signal:abort.signal});
    if(result.status>=500&&cached)return cached;
    if(valid(result,key)){try{await cache.put(key,result.clone())}catch(error){if(abort.signal.aborted&&cached)return cached;/* The live response remains usable. */}}
    return result;
  }catch(error){
    if(cached)return cached;
    return new Response('Connect to the internet once to prepare Kirana List for offline use.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}});
  }finally{if(timeout!==null)clearTimeout(timeout)}
}
self.addEventListener('fetch', event=>{
  const req=event.request,url=new URL(req.url);
  if(req.method!=='GET'||url.origin!==BASE.origin)return;
  const path=url.origin+url.pathname;
  const key=path===SHELL||path===INDEX?SHELL:path===MANIFEST?MANIFEST:path===WORKER?WORKER:null;
  // Do not intercept any other repository, external URLs, or form requests.
  if(key)event.respondWith(networkFirst(req,key));
});
