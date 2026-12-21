// node shot.js <n> <out.png> : giveaway.html?s=n -> PNG 1080x1920
const {chromium}=require('playwright');
(async()=>{const [,,n,out]=process.argv;const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
 await p.goto('file://'+__dirname+'/giveaway.html?s='+n);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 
 
 await p.screenshot({path:out});await b.close();})();
