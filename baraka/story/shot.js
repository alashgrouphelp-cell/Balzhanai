// story.html -> PNG (1080x1920)
const {chromium}=require('playwright');
(async()=>{const [,,src,out,sc]=process.argv;const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+(sc||1)});
 await p.goto('file://'+__dirname+'/'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:out});await b.close();})();
