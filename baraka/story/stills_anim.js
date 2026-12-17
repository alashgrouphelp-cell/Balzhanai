const {chromium}=require('playwright');
(async()=>{const out=process.argv[2],ts=process.argv.slice(3);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/story_anim.html');await p.evaluate(()=>window.ready);await p.waitForTimeout(300);
 for(const t of ts){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${out}/a_${t}.png`});}await b.close();})();
