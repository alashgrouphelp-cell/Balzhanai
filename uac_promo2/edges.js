// list visible elements that cross the 60px side safe margin
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[2]);
await p.evaluate(async()=>{await document.fonts.load('800 50px Srf','ӘҒҚ');await document.fonts.load('italic 700 50px Srf','ҚҢ');await document.fonts.ready});
const bad=new Set();
for(let f=0;f<23.6*10;f++){const t=f/10;const r=await p.evaluate(t=>{render(t);const o=[];document.querySelectorAll('body *').forEach(e=>{if(['conf','rib','end','pol','panel'].includes(e.id)||e.closest('#conf,#rib'))return;let op=1,n=e;while(n&&n!==document.body){op*=+getComputedStyle(n).opacity;n=n.parentElement}if(op<.05)return;const r=e.getBoundingClientRect();if(r.width<2||r.width>=1080)return;if(r.left<55||r.right>1025)o.push((e.id||e.className||e.tagName)+':'+Math.round(r.left)+'-'+Math.round(r.right))});return o},t);r.forEach(x=>bad.add(x.split(':')[0]+' @'+t.toFixed(1)+' '+x.split(':')[1]))}
const g={};[...bad].forEach(x=>{const k=x.split(' @')[0];(g[k]=g[k]||[]).push(x.split(' @')[1])});console.log(Object.entries(g).map(([k,v])=>k+': '+v.length+' frames, e.g. '+v[0]+' .. '+v[v.length-1]).join('\n')||'none');await b.close()})();
