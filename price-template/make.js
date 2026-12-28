const {chromium}=require('playwright');const fs=require('fs');
const f=(p,s,w)=>['cyrillic-ext','cyrillic','latin'].map(x=>{const q=`node_modules/@fontsource/${p}/files/${p}-${x}-${w}-normal.woff2`;
const r={'cyrillic-ext':'U+0460-052F,U+20B4,U+2DE0-2DFF,U+A640-A69F',cyrillic:'U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116',latin:'U+0000-00FF,U+2000-206F'}[x];
return `@font-face{font-family:${s};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(q).toString('base64')});unicode-range:${r}}`}).join('');
const css=f('montserrat','M',300)+f('montserrat','M',400)+f('cormorant-garamond','C',500)+`*{margin:0}body{width:1080px;height:1920px;font-family:M}svg{display:block}`;
const G='#D9B25F';
const frame=(t)=>`<path fill="#0B0A09" fill-rule="evenodd" d="M0 0H1080V1920H0Z M70 230V1310H1010V230Z"/>
<rect x="54" y="214" width="972" height="1112" fill="none" stroke="${G}" stroke-width="1.5"/>
${t?`<text x="540" y="145" text-anchor="middle" font-family="C" font-weight="500" font-size="62" letter-spacing="8" fill="${G}">ДҮКЕН АТАУЫ</text>`:''}
${[0,1,2].map(i=>{const y=1445+i*120;return `<line x1="70" x2="1010" y1="${y+34}" y2="${y+34}" stroke="${G}" stroke-opacity=".55" stroke-width="1.5"/><circle cx="70" cy="${y+34}" r="5" fill="${G}"/>`+(t?`<text x="70" y="${y+6}" font-family="M" font-weight="400" font-size="36" fill="#EFE6D4">${['Жүзік','Сырға','Алқа'][i]}</text><text x="1010" y="${y+6}" text-anchor="end" font-family="M" font-weight="300" font-size="54" fill="#fff">000 000 ₸</text>`:'')}).join('')}`;
const call=(x,y,X,Y,n,t)=>{const d=X>x?1:-1,e=X+d*230;return `<g><polyline points="${x},${y} ${X},${Y} ${e},${Y}" fill="none" stroke="#fff" stroke-width="2.5"/><circle cx="${x}" cy="${y}" r="7" fill="#fff"/><circle cx="${x}" cy="${y}" r="15" fill="none" stroke="#fff" stroke-width="1.5"/>${t?`<text x="${Math.min(X,e)}" y="${Y-64}" font-family="M" font-weight="400" font-size="27" fill="#fff">${n}</text><text x="${Math.min(X,e)}" y="${Y-16}" font-family="M" font-weight="300" font-size="44" fill="#fff">000 000 ₸</text>`:''}</g>`};
const photo=`<defs><linearGradient id="b" x2="1" y2="1"><stop stop-color="#8E8B76"/><stop offset="1" stop-color="#5F5D4E"/></linearGradient></defs><rect x="70" y="230" width="940" height="1080" fill="url(#b)"/>
<g fill="none" stroke="#E9C777" stroke-width="9"><circle cx="330" cy="560" r="85"/><circle cx="670" cy="770" r="38"/><circle cx="800" cy="770" r="38"/><path d="M190 850Q330 1190 470 850" stroke-width="5"/></g><g fill="#F6E3AE"><path d="M330 425l34 28-34 38-34-38z"/><circle cx="670" cy="820" r="17"/><circle cx="800" cy="820" r="17"/><circle cx="330" cy="1035" r="24"/></g>`;
const svg=(w,h,c)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${c}</svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const o=(process.argv[2]);fs.mkdirSync(o,{recursive:true});
for(const [n,w,h,c] of [['1-ulgi.png',1080,1920,photo+frame(1)+call(364,453,470,380,'Жүзік',1)+call(817,820,710,1000-0,'',0).replace(/.*/s,'')+call(800,732,700,640,'',0).replace(/.*/s,'')+call(670,732,720,640,'Сырға',1)+call(354,1035,480,1160,'Алқа',1)],
['2-ramka-bos.png',1080,1920,frame(0)],['3-syzyq-on.png',420,180,call(30,150,140,50,'',0)],['4-syzyq-sol.png',420,180,call(390,150,280,50,'',0)]]){
await p.setViewportSize({width:w,height:h});await p.setContent(`<style>${css}body{width:auto;height:auto;background:transparent}</style>`+svg(w,h,c));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o+'/'+n,omitBackground:true})}
await b.close()})()
