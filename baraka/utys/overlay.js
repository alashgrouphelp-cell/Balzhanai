// Overlay graphics for the BARAKA giveaway reel. render(t): t = output seconds (30 fps).
// All cue times below are SOURCE seconds (word timings of the raw video) and are mapped through the cuts.
const SEGS=[[0,1.62],[1.74,3.80],[3.80,5.86],[5.96,19.80],[20.14,22.00],[22.00,28.00],[28.00,33.46],[33.46,35.80],[35.80,37.90]];
function o(s){return o0(s)-0.06;}
function o0(s){let acc=0;for(const [a,b] of SEGS){if(s<a)return acc;if(s<=b)return acc+s-a;acc+=b-a;}return acc;}
const G=[
 {out:1.58,L:[{s:'n',t:'Достар,',at:0.02},{s:'B',t:'сіздерге жақсы',at:.36},{s:'wb',t:'жаңалығымыз бар!',at:.96}]},
 {out:3.36,L:[{s:'bb',t:'BARAKA №1',at:1.78},{s:'n',t:'компаниясы',at:2.72}]},
 {out:5.80,L:[{s:'wb',t:'жаңа өнімдерін',at:3.36},{s:'n',t:'сіздерге',at:4.38},{s:'B',t:'сыйға тартпақ',at:4.82}]},
 {out:8.38,L:[{s:'n',t:'Бұл жолы біз',at:5.96},{s:'bb',t:'2 жеңімпазды',at:6.46},{s:'i',t:'анықтайтын боламыз',at:7.06}]},
 {out:9.62,L:[{s:'n',t:'Екі',at:8.52},{s:'B',t:'ұтыс иесі',at:8.72},{s:'i',t:'болады',at:9.30}]},
 {out:11.70,L:[{s:'n',t:'Сыйлыққа:',at:9.70},{s:'bb',t:'BARAKA семечкасы',at:10.52}]},
 {out:13.22,L:[{s:'wb',t:'сухарики',at:11.82},{s:'i',t:'со вкусом шашлыка',at:12.40}]},
 {out:14.86,L:[{s:'B',t:'премиум құрт,',at:13.34},{s:'B',t:'био құрт,',at:14.32}]},
 {out:15.66,L:[{s:'bb',t:'Crispy сухарик',at:14.92}]},
 {out:17.92,L:[{s:'n',t:'және',at:15.70},{s:'wb',t:'груша құрт',at:16.00},{s:'i',t:'смайликтерімен',at:17.10}]},
 {out:19.60,L:[{s:'bb',t:'WOW Taste',at:17.94},{s:'n',t:'кукурузы бар',at:18.84}]},
 {out:21.95,L:[{s:'B',t:'өте оңай!',at:21.34}]},
 {out:30.50,L:[{s:'N',t:'28',cnt:28,at:28.68},{s:'bb',t:'ЖЕЛТОҚСАН',at:29.60}]},
 {out:33.44,L:[{s:'n',t:'күні',at:30.62},{s:'B',t:'жеңімпазды',at:30.90},{s:'i',t:'бірге анықтаймыз',at:31.86}]},
 {out:35.78,L:[{s:'n',t:'рандомайзер арқылы',at:33.50},{s:'wb',t:'кездейсоқ',at:34.74},{s:'i',t:'таңдаймыз',at:35.26}]},
 {out:99,L:[{s:'B',t:'бақ сынаңыз!',at:35.82},{s:'bb',t:'Сәттілік!',at:36.20},{s:'n',t:'қатысып үлгеріңіздер',at:36.68}]},
];
const LIST=[ // [source time, html]
 [22.02,'<b>BARAKA SHOP №1</b> парақшасына тіркеліңіз'],
 [24.16,'Соңғы 5 рилске <b>лайк</b> басыңыз'],
 [25.96,'<b>Коммент</b> жазыңыз'],
 [26.66,'Комментарийге <b>5 досыңызды</b> белгілеңіз'],
];
const LIST_IN=21.88, LIST_OUT=28.55, CARD_IN=19.50, CARD_OUT=21.0, BADGE=[0.15,5.75];
const GAP={n:10,i:10,B:6,N:-10,wb:16,bb:14};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-cl(x),3),eb=(p,c=1.8)=>{p=cl(p);return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const stage=document.getElementById('stage'),groups=[];
for(const g of G){const el=document.createElement('div');el.className='grp';const items=[];
 g.L.forEach((l,k)=>{let node,bg=null;
  if(l.s==='wb'||l.s==='bb'){node=document.createElement('div');node.className='box '+l.s;bg=document.createElement('div');bg.className='bgk';const tx=document.createElement('span');tx.className='tx';tx.textContent=l.t;node.append(bg,tx);}
  else{node=document.createElement('div');node.className='ln '+l.s;node.textContent=l.t;}
  if(k>0)node.style.marginTop=GAP[l.s]+'px';el.appendChild(node);items.push({l,node,bg,at:o(l.at)});});
 stage.insertBefore(el,document.getElementById('list'));groups.push({el,items,out:o(g.out)});}
const list=document.getElementById('list'),rows=LIST.map(([s,h],i)=>{const r=document.createElement('div');r.className='it';
 r.innerHTML=`<div class="ck"><span>${i+1}</span><svg viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div><div class="tx">${h}</div>`;
 list.appendChild(r);return {r,at:o(s)};});
const card=document.getElementById('card'),badge=document.getElementById('badge');
window.CUES={card:[o(CARD_IN),o(CARD_OUT)],list:[o(LIST_IN),o(LIST_OUT)],rows:rows.map(r=>r.at),groups:groups.map(g=>g.items.map(i=>[i.at,i.l.s])),cuts:[o(1.62),o(5.86),o(19.80),o(28.0),o(33.46),o(35.80)]};
window.render=function(t){
 // captions
 for(const g of groups){const f0=g.items[0].at;if(t<f0-.05||t>g.out+.3){g.el.style.display='none';continue;}g.el.style.display='flex';
  const ex=cl((t-g.out)/.17);g.el.style.opacity=1-ex;g.el.style.filter=ex>0?`blur(${ex*14}px)`:'none';g.el.style.transform=`translateY(${-ex*20}px)`;
  for(const it of g.items){const k=t-it.at,n=it.node;if(k<0){n.style.visibility='hidden';continue;}n.style.visibility='visible';
   const rot=n.classList.contains('box')?' rotate(-1.6deg)':'';
   if(it.bg){it.bg.style.transform=`scaleX(${eo(k/.2)})`;const tx=n.querySelector('.tx');tx.style.opacity=cl((k-.08)/.15);n.style.transform=`scale(${.9+.1*eb(k/.3)})`+rot;n.style.opacity=1;n.style.filter='none';}
   else if(it.l.s==='N'){const p=cl(k/.6);n.textContent=Math.max(1,Math.round(28*eo(p)));n.style.transform=`scale(${.6+.4*eb(k/.4,2.2)})`;n.style.opacity=cl(k/.1);}
   else{const p=cl(k/.25);n.style.opacity=p;n.style.filter=p<1?`blur(${(1-p)*10}px)`:'none';n.style.transform=`translateY(${(1-eo(p))*26}px)`;}}}
 // badge
 const bi=cl((t-BADGE[0])/.35),bo=cl((t-o(BADGE[1]))/.25);badge.style.opacity=bi*(1-bo);
 badge.style.transform=`translateX(-50%) translateY(${(1-eo(bi))*-80-bo*40}px) scale(${.7+.3*eb(bi,2)}) rotate(${Math.sin(t*3)*2}deg)`;
 // title card: circular reveal in, slide up out
 const [ci,co]=CUES.card,p=cl((t-ci)/.35),q=cl((t-co)/.3);
 if(t<ci||q>=1)card.style.display='none';else{card.style.display='flex';card.style.clipPath=`circle(${eo(p)*1200}px at 540px 960px)`;card.style.transform=`translateY(${-eo(q)*1920}px)`;
  const g=card.querySelector('.gift');g.style.transform=`scale(${eb(cl((t-ci-.1)/.4),2.4)}) rotate(${Math.sin(t*5)*6}deg)`;
  const tt=card.querySelector('.t1');tt.style.opacity=cl((t-ci-.2)/.2);tt.style.transform=`translateY(${(1-eo((t-ci-.2)/.35))*60}px)`;}
 // checklist
 const [li,lo]=CUES.list,lp=cl((t-li)/.4),lq=cl((t-lo)/.25);
 if(t<li||lq>=1)list.style.display='none';else{list.style.display='block';list.style.opacity=cl((t-li)/.15)*(1-lq);
  list.style.transform=`translateY(${(1-eo(lp))*500+lq*60}px) scale(${1-lq*.05})`;list.style.filter=lq>0?`blur(${lq*12}px)`:'none';
  rows.forEach(({r,at},i)=>{const k=cl((t-at)/.3);r.style.opacity=k;r.style.transform=`translateX(${(1-eo(k))*-60}px)`;
   const tick=cl((t-(rows[i+1]?rows[i+1].at:lo-.6)+.25)/.3);const ck=r.querySelector('.ck');ck.style.background=tick>0?'#2DBE6C':'#233C93';
   ck.querySelector('span').style.opacity=1-tick;ck.querySelector('path').style.strokeDashoffset=1-eo(tick);ck.style.transform=`scale(${1+.25*Math.sin(Math.PI*tick)})`;});}
};
window.ready=document.fonts.ready;
