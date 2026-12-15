// Renders transparent caption frames and pipes them as PNG to stdout
const {chromium}=require('playwright');
(async()=>{const [,,a,b,fps='30']=process.argv;const b0=await chromium.launch();
const p=await b0.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/captions.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([...'ӘәҒғҚқҢңӨөҰұҮүІі'].map(()=>0)));
const F=+fps;const n0=Math.round(+a*F),n1=Math.round(+b*F);
for(let n=n0;n<n1;n++){await p.evaluate(t=>seek(t),n/F);
 const buf=await p.screenshot({omitBackground:true,type:'png'});process.stdout.write(buf);}
await b0.close()})();
