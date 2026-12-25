{
const $=i=>document.getElementById(i),hud=$('hud'),mira=$('mira'),cena=$('cena'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
let pic='w',atual='diamond',mexeu=false;
const sin=['✘\ufe0e ','✔\ufe0e ',''];
function mostra(k){atual=k;const h=H[k],f=h[pic];
 hud.innerHTML=`<img src="${A}a/i_${h.ic||k}.png" alt=""><div><b>${h.n}</b>${f?`<span class="c${f[0]}">${sin[f[0]]}${f[1]}</span>`:''}${h.v?`<span><u></u>${h.v} / ${h.v}</span>`:''}${h.ok?`<span class="c1">${h.ok}</span>`:''}${h.x?`<span class="c2">${h.x[0]}: <em>${h.x[1]}</em></span>`:''}<i>Minecraft</i></div>${f?`<img class="f" src="${A}a/i_${f[2]}.png" alt="">`:''}`}
function troca(p){pic=p;document.querySelectorAll('.barra button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p));mostra(atual)}
function centro(k){const b=cena.querySelector(`[data-k=${k}]`).style,n=v=>parseFloat(v);mira.style.left=n(b.left)+n(b.width)/2+'%';mira.style.top=n(b.top)+n(b.height)/(k==='grass'?4:2)+'%'}
const palco=cena.querySelector('.palco');
function segue(e){const r=palco.getBoundingClientRect();mexeu=true;mira.style.transition='none';mira.style.left=(e.clientX-r.left)/r.width*100+'%';mira.style.top=(e.clientY-r.top)/r.height*100+'%';const b=document.elementsFromPoint(e.clientX,e.clientY).find(x=>x.classList&&x.classList.contains('pt'));if(b){if(b.dataset.k!==atual)mostra(b.dataset.k)}}
palco.addEventListener('pointermove',segue);palco.addEventListener('pointerdown',segue);
cena.addEventListener('focusin',e=>{const k=e.target.dataset.k;if(k&&e.target.matches(':focus-visible')){mexeu=true;mostra(k);centro(k)}});
cena.querySelector('.barra').onclick=e=>{const b=e.target.closest('button');if(b){mexeu=true;troca(b.dataset.p);}};
mostra('diamond');centro('diamond');
// enquanto ninguém mexe, a mira passeia sozinha
const roteiro=[['diamond','w'],['diamond','i'],['lib','i'],['sprout','i'],['cow','i'],['comp','w'],['moss','w']].filter(x=>innerWidth>560||x[0]!=='cow');let n=0;
if(!calmo){const t=setInterval(()=>{if(mexeu)return clearInterval(t);n=(n+1)%roteiro.length;const[k,p]=roteiro[n];atual=k;troca(p);centro(k)},2600)}
// vídeos só tocam na tela; clique pausa
const vs=document.querySelectorAll('video:not(#gravado)');
if('IntersectionObserver'in window&&!calmo){const io=new IntersectionObserver(l=>l.forEach(x=>{const v=x.target;if(x.isIntersecting&&!v.dataset.pare)v.play().catch(()=>{});else v.pause()}),{threshold:.35});vs.forEach(v=>io.observe(v))}else vs.forEach(v=>v.controls=true);
vs.forEach(v=>v.addEventListener('click',()=>{if(v.controls)return;if(v.paused){delete v.dataset.pare;v.play()}else{v.dataset.pare=1;v.pause()}}));
// sons: o botão leva o vídeo gravado até aquele momento; a onda acende enquanto dura
const gr=$('gravado'),bs=[...document.querySelectorAll('.sons button')];let ate=0;
const luz=()=>{const t=gr.currentTime;bs.forEach(b=>{const a=+b.dataset.a,f=+b.dataset.b,on=!gr.paused&&t>=a&&t<f;b.classList.toggle('toca',on);b.querySelectorAll('.onda i').forEach((x,j)=>x.classList.toggle('v',on&&j/24<=(t-a-.3)/Math.min(1.2,f-a-.3)))});
 if(ate&&t>=ate){ate=0;gr.pause()}if(!gr.paused)requestAnimationFrame(luz)};
gr.addEventListener('play',()=>requestAnimationFrame(luz));gr.addEventListener('pause',luz);
bs.forEach(b=>b.onclick=()=>{ate=0;gr.muted=false;const vai=()=>{gr.currentTime=+b.dataset.a;ate=+b.dataset.b;gr.play().catch(()=>{})};if(gr.readyState)vai();else{gr.addEventListener('loadedmetadata',vai,{once:true});gr.load()}});
$('lingua').onchange=async e=>{const l=e.target.value,u=(A||'./')+(l==='en'?'':l+'/');
 if(/github\.io$|^localhost$/.test(location.hostname)){location.href=u+location.hash;return}
 // prévia fora do site: troca a página sem mudar de endereço
 try{const h=await(await fetch(u+'index.html')).text(),y=scrollY,o=l==='en'?'':'../',d=new DOMParser().parseFromString(h,'text/html');
  d.querySelectorAll('[src],[poster]').forEach(x=>['src','poster'].forEach(a=>{const v=x.getAttribute(a);if(v)x.setAttribute(a,A+v.slice(o.length))}));
  document.documentElement.lang=d.documentElement.lang;const s=d.querySelector('body>script').textContent.replace(/,A="[^"]*"/,',A='+JSON.stringify(A));d.querySelector('body>script').remove();document.body.innerHTML=d.body.innerHTML;
  new Function(s)();scrollTo(0,y)}catch(x){}};
}
