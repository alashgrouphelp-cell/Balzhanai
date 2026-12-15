const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/independence.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.waitForTimeout(400);
await p.screenshot({path:__dirname+'/baraka_tauelsizdik_9x16.png'});await b.close()})();
