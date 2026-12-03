const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,process.env.PAGE||'protein.html'));await p.evaluate(()=>document.fonts.ready);
const D=await p.evaluate(()=>window.DUR);const bad=new Set();
for(let t=0;t<D;t+=0.1){await p.evaluate(t=>seek(t),t);for(const v of await p.evaluate(()=>checkSafe()))bad.add(`${t.toFixed(1)} ${v}`)}
console.log(bad.size?[...bad].join('\n'):'ALL TEXT INSIDE SAFE ZONE');await b.close()})();
