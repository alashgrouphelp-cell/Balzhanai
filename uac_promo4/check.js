// report visible overlay elements intersecting face boxes
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const faces=fs.readFileSync(process.argv[3],'utf8').trim().split('\n').map(l=>{const m=l.match(/([\d.]+) x(\d+)-(\d+) y(\d+)-(\d+)/);return {t:+m[1],x0:+m[2]-30,x1:+m[3]+30,y0:+m[4]-90,y1:+m[5]+20}});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[2]);
await p.evaluate(async()=>{await document.fonts.load('800 50px Montserrat','Абвәғқ');await document.fonts.load('700 50px Montserrat','Абвәғқ');await document.fonts.load('300 50px Montserrat','Абвәғқ');await document.fonts.load('500 50px Montserrat','Абвәғқ');await document.fonts.ready});
for(const f of faces){const hits=await p.evaluate(([t,f])=>{render(t);const out=[];
 document.querySelectorAll('body *').forEach(e=>{if(!e.id||['dip','sub','end','scrim'].includes(e.id))return;let o=1,n=e;while(n&&n!==document.body){o*=+getComputedStyle(n).opacity;n=n.parentElement}if(o<.05)return;
 const r=e.getBoundingClientRect();if(r.width<2)return;if(r.right>f.x0&&r.left<f.x1&&r.bottom>f.y0&&r.top<f.y1)out.push(e.id)});return out},[f.t,f]);
 if(hits.length)console.log(f.t,hits.join(','))}
await b.close()})();
