// Deterministic animation for review.html: render(t) seconds. Also fits font size and exposes SCHED for the SFX.
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lin=(t,a,b)=>cl((t-a)/(b-a));
const eOut=p=>1-Math.pow(1-p,3), eBk=(p,c=1.7)=>1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);
const $$=s=>[...document.querySelectorAll(s)];
const words=$$('#title span'),dash=$$('.dash'),spk=$$('.spk'),foot=document.getElementById('foot');
const bok=$$('.bok').map((e,i)=>({e,o:parseFloat(e.style.opacity),ph:i*1.7}));
const cards=$$('.card');
window.ready=document.fonts.ready.then(()=>new Promise(r=>{
  // shrink the bubble font until everything fits between the title and the footer
  let fs=46;const L=document.getElementById('list');
  const fit=()=>{L.style.setProperty('--fs',fs+'px');const h=cards.reduce((a,c)=>a+c.offsetHeight,0)+84*(cards.length-1);return h<=1370;};
  const imgs=$$('img');Promise.all(imgs.map(i=>i.complete?1:new Promise(z=>i.onload=z))).then(()=>{while(!fit()&&fs>32)fs--;r(fs);});
}));
// timeline
const SCHED=[];let T=1.0;const plan=cards.map((c,i)=>{const p={c,t:T,b:[]};SCHED.push({t:T,k:'card'});
  let tb=T+.35;for(const w of c.querySelectorAll('.bw')){const r=w.querySelector('.r');p.b.push({w,t:tb,r,tr:tb+.3});SCHED.push({t:tb,k:'pop'});if(r)SCHED.push({t:tb+.3,k:'react'});tb+=r?.6:.38;}
  T=tb+.25;return p;});
const TF=T+.1;SCHED.push({t:TF,k:'foot'});SCHED.push({t:TF+.5,k:'spark'});window.SCHED=SCHED;
window.render=function(t){
  document.getElementById('s').style.filter=`brightness(${.35+.65*eOut(lin(t,0,.6))})`;
  for(const b of bok){b.e.style.transform=`translate(${Math.sin(t*.5+b.ph)*24}px,${-t*10}px)`;b.e.style.opacity=b.o*(.7+.3*Math.sin(t*1.2+b.ph));}
  words.forEach((w,i)=>{const p=lin(t,.2+i*.25,.65+i*.25);w.style.opacity=lin(t,.2+i*.25,.3+i*.25);w.style.transform=`translateY(${(1-eOut(p))*40}px) scale(${.6+.4*eBk(p,2)})`;});
  dash.forEach((d,i)=>{const p=lin(t,.55+(i%3)*.06,.9+(i%3)*.06);d.style.opacity=p>0?1:0;d.style.scale=`1 ${eBk(p,2)}`;});
  plan.forEach((p,i)=>{const q=lin(t,p.t,p.t+.5),dir=i%2?1:-1;const fl=t>p.t+.5?Math.sin((t-p.t)*1.3+i*2)*5:0;
    p.c.style.opacity=lin(t,p.t,p.t+.2);p.c.style.transform=`translateX(${(1-eOut(q))*dir*-260}px) translateY(${fl}px) rotate(${(1-eOut(q))*dir*-4}deg) scale(${.9+.1*eBk(q,1.4)})`;
    const qb=p.c.querySelector('.q'),qq=lin(t,p.t+.25,p.t+.6);qb.style.transform=`scale(${eBk(qq,2.4)}) rotate(${(1-qq)*-90}deg)`;
    for(const b of p.b){const k=lin(t,b.t,b.t+.32);b.w.style.opacity=lin(t,b.t,b.t+.1);b.w.style.transformOrigin='0 100%';b.w.style.transform=`translateY(${(1-eOut(k))*30}px) scale(${.7+.3*eBk(k,2)})`;
      if(b.r){const r=lin(t,b.tr,b.tr+.3);b.r.style.transform=`scale(${eBk(r,2.6)})`;}}});
  const f=lin(t,TF,TF+.5);foot.style.opacity=f;foot.style.transform=`translateY(${(1-eOut(f))*40}px)`;
  spk.forEach((s,i)=>{const k=t-TF-.4-i*.3;const v=k>0?Math.pow(Math.max(0,Math.sin(k*2.2)),2):0;s.style.opacity=v;s.style.transform=`scale(${.3+.9*v}) rotate(${t*40}deg)`;});
};
