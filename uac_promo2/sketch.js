const {chromium}=require('playwright');
(async()=>{const [,,html,dir,...ts]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(async()=>{await document.fonts.load('800 50px Srf','ӘәҒғҚқҢңӨөҰұҮүҺһІі АБВ abc −%');await document.fonts.load('italic 700 50px Srf','ӘәҒғҚқҢңӨөҰұҮүІі АБ ab');await document.fonts.load('50px "Noto Color Emoji"','🎄');await document.fonts.ready});
for(const t of ts){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${dir}/o_${t}.png`,omitBackground:true});}
await b.close();})();
