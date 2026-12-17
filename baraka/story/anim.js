// Animation layer for story.html -> story_anim.html. Exposes render(t), deterministic per frame.
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lin=(t,a,b)=>cl((t-a)/(b-a));
const eOut=p=>1-Math.pow(1-p,3), eInOut=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const eBack=p=>{const c=2.2;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
// split headline into animated lines
const q=$('#q');
q.innerHTML=`<span class="a"><span class="ln">Готовы открыть</span><span class="ln">для себя</span></span><span class="b"><span class="ln g">настоящий</span><span class="ln g">вкус?</span></span>`;
const st=document.createElement('style');st.textContent=`
#q .ln{display:block}
#q .b{background:none;-webkit-background-clip:border-box;color:inherit;filter:none}
#q .g{background:linear-gradient(110deg,rgba(255,255,255,0) 42%,rgba(255,255,255,.95) 50%,rgba(255,255,255,0) 58%) var(--sx,-200%) 0/250% 100% no-repeat,
 linear-gradient(180deg,#FFF5CF 0%,#F6CF62 45%,#D99A27 70%,#FBE08F 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 6px 14px rgba(8,12,40,.5))}
#pw{position:absolute;left:545px;top:1290px}
#pw #pack{position:relative;left:0;top:0;transform:none;display:block}
#psh{position:absolute;inset:0;overflow:hidden;-webkit-mask:url(assets/pack.png) center/100% 100% no-repeat;mask:url(assets/pack.png) center/100% 100% no-repeat}
#psh i{position:absolute;top:-10%;height:120%;width:26%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,250,225,.75),rgba(255,255,255,0));transform:skewX(-18deg)}`;
document.head.appendChild(st);
const pack=$('#pack'),pw=document.createElement('div');pw.id='pw';pack.parentNode.insertBefore(pw,pack);pw.appendChild(pack);
const psh=document.createElement('div');psh.id='psh';psh.innerHTML='<i></i>';pw.appendChild(psh);const pshi=psh.querySelector('i');
const lines=$$('#q .ln'),logo=$('#logo'),hi=$('#hi'),dash=$$('.dash'),spk=$$('.spk'),glow=$('#glow'),rays=$('#rays'),shadow=$('#shadow'),orn=$('.orn');
const snow=$$('.snow').map((e,i)=>({e,y:parseFloat(e.style.top),x:parseFloat(e.style.left),v:60+(i*37)%110,w:(i*13)%7}));
const bok=$$('.bok').map((e,i)=>({e,x:parseFloat(e.style.left),y:parseFloat(e.style.top),o:parseFloat(e.style.opacity),ph:i*1.7}));
const LT=[1.0,1.18,1.55,1.75];           // headline line starts
window.render=function(t){
  // background life
  orn.style.transform=`translateY(${-t*6}px)`;
  rays.style.transform=`rotate(${t*6}deg)`;rays.style.opacity=.16*lin(t,1.8,2.6);
  for(const s of snow){const y=(s.y+t*s.v)%1960-20;s.e.style.top=y+'px';s.e.style.left=(s.x+Math.sin(t*1.3+s.w)*12)+'px';}
  for(const b of bok){b.e.style.transform=`translate(${Math.sin(t*.5+b.ph)*24}px,${-t*10}px)`;b.e.style.opacity=b.o*(.7+.3*Math.sin(t*1.2+b.ph));}
  document.getElementById('s').style.filter=`brightness(${.35+.65*eOut(lin(t,0,.6))})`;
  // logo + greeting
  const lp=lin(t,.15,.65);logo.style.opacity=lin(t,.15,.3);logo.style.transform=`translateX(-50%) scale(${.4+.6*eBack(lp)})`;
  const hp=lin(t,.55,1.0);hi.style.opacity=lin(t,.55,.68);hi.style.transform=`translateX(-50%) rotate(${-2+(1-eOut(hp))*-10}deg) scale(${.5+.5*eBack(hp)})`;
  // headline lines
  lines.forEach((l,i)=>{const p=lin(t,LT[i],LT[i]+.45);const gold=i>=2;
    l.style.opacity=lin(t,LT[i],LT[i]+.2);
    l.style.transform=gold?`scale(${1.35-.35*eBack(p)})`:`translateY(${(1-eOut(p))*50}px)`;
    if(gold){const sp=lin(t,2.3+(i-2)*.15,3.0+(i-2)*.15);l.style.setProperty('--sx',(-200+sp*300)+'%');}});
  dash.forEach((d,i)=>{const p=lin(t,1.9+i*.05,2.25+i*.05);d.style.opacity=p>0?1:0;d.style.scale=`1 ${eBack(p)}`;});
  // product drop-in, then float
  const pp=lin(t,1.95,2.6),land=(p=>{const c=1.0;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)})(pp);
  const fl=t>2.6?Math.sin((t-2.6)*1.6)*10:0, rot=-5+(1-eOut(pp))*10+(t>2.6?Math.sin((t-2.6)*1.1)*1.2:0);
  pw.style.transform=`translate(-50%,-50%) translateY(${(1-land)*900+fl}px) rotate(${rot}deg)`;pw.style.opacity=lin(t,1.95,2.1);
  shadow.style.opacity=lin(t,2.3,2.6)*(1-.15*Math.sin((t-2.6)*1.6));
  const g=lin(t,2.4,2.9);glow.style.opacity=g*(.9+.1*Math.sin(t*2));glow.style.transform=`scale(${.6+.4*eOut(g)+(t>2.9?.03*Math.sin(t*2):0)})`;
  // product shine sweeps
  for(const [a,b] of [[3.0,3.8],[6.0,6.8]]){if(t>=a-.01&&t<=b+.01){pshi.style.left=(-35+lin(t,a,b)*150)+'%';}}
  if(t<3.0||(t>3.8&&t<6.0)||t>6.8)pshi.style.left='-60%';
  // sparkles twinkle
  spk.forEach((s,i)=>{const k=t-2.7-i*.22;const v=k>0?Math.pow(Math.max(0,Math.sin(k*2.4)),2):0;s.style.opacity=v;s.style.transform=`scale(${.3+.9*v}) rotate(${t*40}deg)`;});
};
window.ready=document.fonts.ready;
