document.addEventListener("DOMContentLoaded",()=>{
 const reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
 const finePointer=window.matchMedia("(hover:hover) and (pointer:fine)").matches;

 /* ---------- Navigation toggle ---------- */
 const toggle=document.querySelector(".nav-toggle"),nav=document.querySelector(".nav");
 if(toggle&&nav)toggle.addEventListener("click",()=>nav.classList.toggle("open"));

 /* ---------- Scroll reveal (staggered) + animated counters ---------- */
 const countUp=el=>{
  const end=parseFloat(el.dataset.count)||0;
  if(reduce){el.textContent=end;return}
  const t0=performance.now(),dur=1600;
  const tick=now=>{const p=Math.min((now-t0)/dur,1),e=1-Math.pow(1-p,3);el.textContent=Math.round(end*e);if(p<1)requestAnimationFrame(tick)};
  requestAnimationFrame(tick);
 };
 const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){
  const el=e.target,sibs=[...el.parentElement.children].filter(c=>c.classList.contains("reveal")),i=Math.max(sibs.indexOf(el),0);
  el.style.transitionDelay=(i%4)*90+"ms";el.classList.add("visible");
  setTimeout(()=>{el.style.transitionDelay=""},1300);
  observer.unobserve(el)}}),{threshold:.12});
 document.querySelectorAll(".reveal").forEach(el=>observer.observe(el));
 const counters=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){countUp(e.target);counters.unobserve(e.target)}}),{threshold:.6});
 document.querySelectorAll("[data-count]").forEach(el=>counters.observe(el));

 /* ---------- Forms (unchanged behaviour) ---------- */
 document.querySelectorAll("input,textarea,select").forEach(el=>{if(!["checkbox","file","hidden"].includes(el.type))el.classList.add("input-control")});
 document.querySelectorAll("form[data-validate]").forEach(form=>form.addEventListener("submit",e=>{
  const fields=[...form.querySelectorAll("input,textarea")].filter(x=>x.type!=="hidden");
  let valid=true;fields.forEach(f=>{f.classList.remove("invalid");if(f.required&&!f.value.trim()){f.classList.add("invalid");valid=false}
   if(f.type==="email"&&f.value&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value)){f.classList.add("invalid");valid=false}
   if(f.name==="password1"&&f.value.length<8){f.classList.add("invalid");valid=false}
  });if(!valid){e.preventDefault();const bad=form.querySelector(".invalid");if(bad)bad.focus()}
 }));

 /* ---------- Flash messages fade out ---------- */
 document.querySelectorAll(".message").forEach((m,i)=>setTimeout(()=>{m.classList.add("hide");setTimeout(()=>m.remove(),700)},5500+i*600));

 /* ---------- Header state + scroll progress ---------- */
 const header=document.querySelector(".site-header"),bar=document.querySelector(".scroll-progress");
 let ticking=false;
 const onScroll=()=>{ticking=false;const y=window.scrollY,max=document.documentElement.scrollHeight-window.innerHeight;
  if(header)header.classList.toggle("scrolled",y>20);
  if(bar)bar.style.setProperty("--p",max>0?(y/max).toFixed(4):0)};
 window.addEventListener("scroll",()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();

 /* ---------- Pointer effects: spotlight, tilt, cursor glow, hero parallax ---------- */
 if(finePointer&&!reduce){
  const glow=document.querySelector(".cursor-glow");let gx=0,gy=0,tx=0,ty=0,gOn=false;
  window.addEventListener("pointermove",e=>{tx=e.clientX;ty=e.clientY;if(glow&&!gOn){glow.classList.add("on");gOn=true}},{passive:true});
  const follow=()=>{gx+=(tx-gx)*.12;gy+=(ty-gy)*.12;if(glow)glow.style.transform=`translate3d(${gx}px,${gy}px,0)`;requestAnimationFrame(follow)};follow();

  document.querySelectorAll(".planet-card,.object-card,.detail-visual").forEach(el=>{
   const tilt=el.classList.contains("detail-visual")?3:6;
   el.addEventListener("pointermove",e=>{
    const r=el.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
    el.style.setProperty("--mx",x+"px");el.style.setProperty("--my",y+"px");
    el.style.setProperty("--rx",((.5-y/r.height)*tilt).toFixed(2)+"deg");
    el.style.setProperty("--ry",((x/r.width-.5)*tilt*1.3).toFixed(2)+"deg");
   });
   el.addEventListener("pointerleave",()=>{el.style.setProperty("--rx","0deg");el.style.setProperty("--ry","0deg")});
  });

  const hv=document.querySelector(".hero-visual");
  if(hv)document.querySelector(".hero").addEventListener("pointermove",e=>{
   const r=hv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
   hv.style.setProperty("--ry",(x*14).toFixed(2)+"deg");hv.style.setProperty("--rx",(-y*12).toFixed(2)+"deg");
  });
  const hero=document.querySelector(".hero");
  if(hero)hero.addEventListener("pointerleave",()=>{if(hv){hv.style.setProperty("--ry","0deg");hv.style.setProperty("--rx","0deg")}});
 }

 /* ---------- Animated starfield (twinkle, parallax, shooting stars) ---------- */
 const canvas=document.getElementById("cosmos");
 if(canvas){
  const ctx=canvas.getContext("2d");
  let w=0,h=0,dpr=1,stars=[],shooters=[],mx=0,my=0,sx=0,sy=0,running=true,nextShot=performance.now()+2500;
  const build=()=>{
   dpr=Math.min(window.devicePixelRatio||1,2);w=window.innerWidth;h=window.innerHeight;
   canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);
   const n=Math.min(280,Math.floor(w*h/6500));
   stars=Array.from({length:n},()=>{const z=Math.random();return{x:Math.random()*w,y:Math.random()*h,z:.15+z*.85,r:.25+z*1.15,sp:.6+Math.random()*2.2,ph:Math.random()*6.28,bright:Math.random()>.965}});
  };
  const spawnShooter=()=>{const a=(Math.PI/180)*(18+Math.random()*24);shooters.push({x:Math.random()*w*.8,y:Math.random()*h*.45,vx:Math.cos(a)*(9+Math.random()*5),vy:Math.sin(a)*(9+Math.random()*5),life:1,len:90+Math.random()*90})};
  const frame=t=>{
   if(!running)return;
   ctx.clearRect(0,0,w,h);
   sx+=(mx-sx)*.05;sy+=(my-sy)*.05;
   const scroll=window.scrollY;
   for(const s of stars){
    let x=s.x+sx*s.z*26,y=s.y+sy*s.z*26-scroll*s.z*.07;
    x=((x%w)+w)%w;y=((y%h)+h)%h;
    const tw=reduce?.75:.4+.6*(.5+.5*Math.sin(t*.001*s.sp+s.ph));
    ctx.globalAlpha=tw*(.35+s.z*.65);ctx.fillStyle="#fff";
    ctx.beginPath();ctx.arc(x,y,s.r,0,6.283);ctx.fill();
    if(s.bright){ctx.globalAlpha=tw*.18;ctx.beginPath();ctx.arc(x,y,s.r*4,0,6.283);ctx.fill();
     ctx.globalAlpha=tw*.5;ctx.fillRect(x-s.r*5,y-.3,s.r*10,.6);ctx.fillRect(x-.3,y-s.r*5,.6,s.r*10)}
   }
   if(!reduce){
    if(t>nextShot){spawnShooter();nextShot=t+4500+Math.random()*6000}
    for(let i=shooters.length-1;i>=0;i--){const s=shooters[i];
     const g=ctx.createLinearGradient(s.x,s.y,s.x-s.vx*s.len/10,s.y-s.vy*s.len/10);
     g.addColorStop(0,"rgba(255,255,255,"+s.life+")");g.addColorStop(1,"rgba(255,255,255,0)");
     ctx.globalAlpha=1;ctx.strokeStyle=g;ctx.lineWidth=1.6;ctx.lineCap="round";
     ctx.beginPath();ctx.moveTo(s.x,s.y);ctx.lineTo(s.x-s.vx*s.len/10,s.y-s.vy*s.len/10);ctx.stroke();
     ctx.fillStyle="#fff";ctx.shadowColor="#fff";ctx.shadowBlur=10;ctx.beginPath();ctx.arc(s.x,s.y,1.4,0,6.283);ctx.fill();ctx.shadowBlur=0;
     s.x+=s.vx;s.y+=s.vy;s.life-=.012;if(s.life<=0||s.x>w+50||s.y>h+50)shooters.splice(i,1)}
   }
   ctx.globalAlpha=1;
   if(!reduce)requestAnimationFrame(frame);
  };
  build();
  let rt;window.addEventListener("resize",()=>{clearTimeout(rt);rt=setTimeout(()=>{build();if(reduce)frame(0)},150)});
  if(finePointer&&!reduce)window.addEventListener("pointermove",e=>{mx=e.clientX/w-.5;my=e.clientY/h-.5},{passive:true});
  document.addEventListener("visibilitychange",()=>{running=!document.hidden;if(running)requestAnimationFrame(frame)});
  requestAnimationFrame(frame);
 }
});
