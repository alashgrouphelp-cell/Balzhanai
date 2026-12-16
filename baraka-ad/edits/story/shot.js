const {chromium}=require('playwright');
(async()=>{const [,,src,out]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1170,height:2080}});
await p.goto('file://'+__dirname+'/'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:out,type:'png'});await b.close()})();
