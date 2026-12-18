// node shot.js N out.png [t]  -> still of review story N (default: final state)
const {chromium}=require('playwright');
(async()=>{const [,,n,out,t]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/review.html#'+n);const fs=await p.evaluate(()=>window.ready);await p.evaluate(t=>render(t),+(t||30));
 await p.waitForTimeout(100);await p.screenshot({path:out});console.log('fs',fs);await b.close();})();
