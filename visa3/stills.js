const {chromium}=require('playwright');
(async()=>{
  const times=process.argv.slice(2).map(Number);
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+__dirname+'/index.html'); await p.evaluate(()=>document.fonts.ready);
  for(const t of times){ await p.evaluate(t=>render(t),t); await p.screenshot({path:`${__dirname}/stills/s_${t.toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:88}); }
  await b.close();
})();
