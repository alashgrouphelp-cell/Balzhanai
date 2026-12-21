// node shot.js <n> <out.png> : story.html?s=n -> PNG 1080x1920
const {chromium}=require('playwright');
(async()=>{const [,,n,out]=process.argv;const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/story.html?s='+n);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const boxes=await p.evaluate(()=>[...document.querySelectorAll('#s'+new URLSearchParams(location.search).get('s')+' .card, .quote')].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [e.className,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}));
 console.log(n,JSON.stringify(boxes));
 await p.screenshot({path:out});await b.close();})();
