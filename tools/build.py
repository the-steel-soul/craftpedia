import json,os,html,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from textos import T,L,NOME,TAG,APROVADO,YT
OUT=sys.argv[1] if len(sys.argv)>1 else '..'
SITE='https://the-steel-soul.github.io/craftpedia/'
CF='https://www.curseforge.com/minecraft/mc-mods/craftpedia';PAT='https://www.patreon.com/the_steel_soul'
BR='<svg viewBox="0 0 28 20" width="28" height="20" aria-hidden="true"><path fill="#009739" d="M0 0h28v20H0z"/><path fill="#fedd00" d="M14 2.4 25.6 10 14 17.6 2.4 10z"/><circle cx="14" cy="10" r="4.4" fill="#012169"/><path d="M9.8 9.1c3-.6 6 .3 8.3 2.4" stroke="#fff" stroke-width="1" fill="none"/></svg>'
# versões: grupo, fabric, forge, neoforge (1 = no CurseForge, 0 = teste final, - = não existe)
G=json.load(open('versoes.json'))
CSS=open('estilo.css').read();JS=open('cena.js').read()
# False quando a versão com os sons estiver no CurseForge
AVISO_SOM=False
# som: começo e fim no vídeo a/sons.mp4
SONS=dict(open=(.6,2.6),page=(2.6,4.4),goal=(4.5,6.5),no=(8.2,9.9),save=(10.3,11.5),close=(11.4,12.7),done=(13.1,14.85),craft=(17.3,19.15))
def onda(a,b):
    import subprocess,array
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a+.3),'-t',str(min(1.2,b-a-.3)),'-i','../a/sons.mp4','-f','s16le','-ac','1','-ar','8000','-'],capture_output=True).stdout
    d=array.array('h',r);n=24;p=max(1,len(d)//n);v=[max(abs(x) for x in d[i*p:(i+1)*p]) for i in range(n)];m=max(v)
    return ''.join(f'<i style="height:{max(1,round(x/m*8))*4}px"></i>' for x in v)
ONDA={k:onda(*v) for k,v in SONS.items()}
def fig(A,f,cap,p=''):
    return f'<figure><div class="filme"><video src="{A}a/{f}.mp4" poster="{A}a/{f}.jpg" width="840" height="720" muted loop playsinline preload="none"></video></div><figcaption><h3>{cap}</h3>{"<p>"+p+"</p>" if p else ""}</figcaption></figure>'
def pagina(i):
    l=L[i];t={k:v[i] for k,v in T.items()};A='' if i==0 else '../'
    url=lambda j:SITE+('' if j==0 else L[j]+'/')
    op=''.join(f'<option value="{L[j]}"{" selected" if j==i else ""}>{NOME[j]}</option>' for j in range(8))
    X='✘︎';V='✔︎'
    H=dict(
     diamond=dict(n=t['o_dia'],w=[0,t['o_iron'],'iron'],i=[1,t['o_iron'],'iron']),
     moss=dict(n=t['o_moss'],w=[1,t['o_wood'],'wood'],i=[1,t['o_wood'],'wood']),
     lib=dict(n=t['o_lib'],v=20),cow=dict(n=t['o_cow'],v=10),
     comp=dict(n=t['o_comp'],w=[2,t['o_axe'],'axe'],i=[2,t['o_axe'],'axe'],x=[t['g_comp'],'5/8']),
     wheat=dict(n=t['o_wheat'],ok=t['g_ripe']),sprout=dict(n=t['o_wheat'],x=[t['g_age'],'57%'],ic='wheat'),
     grass=dict(n=t['o_grass'],w=[2,t['o_shov'],'shovel'],i=[2,t['o_shov'],'shovel']))
    P=[('grass',0,64,100,36),('cow',14.6,30,14.4,24),('comp',32,37,9,17),('wheat',38,39,23.5,20),('lib',56.5,24,6.5,15),('diamond',63.7,24.5,8.8,13),('moss',71.4,36,6.5,14),('sprout',45.7,44,8.3,15)]
    pts=''.join(f'<button class="pt" data-k="{k}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%" aria-label="{html.escape(H[k]["n"])}"></button>' for k,x,y,w,h in P)
    acoes=f'<div class="acoes"><a class="bt" href="{CF}">{t["get"]}</a><a class="bt b" href="{PAT}">{t["give"]}</a></div>'
    if not APROVADO: acoes+=f'<small>{t["rv"]}</small>'
    hud=lambda f,c:f'<figure><img src="{A}a/hud_{f}.jpg" width="760" height="440" alt="{html.escape(c)}" loading="lazy"><figcaption>{c}</figcaption></figure>'
    foto=lambda f,c:f'<figure><img src="{A}a/p_{f}.jpg" width="480" height="480" alt="{html.escape(c)}" loading="lazy"><figcaption>{c}</figcaption></figure>'
    simb=list(zip('@#$%^&',t['s'].split('|'),['create','logs','fire','redstone','red','diamond_']))
    teclas=[('R','k1'),('U','k2'),('A','k3'),('Ctrl+F','k4'),('Ctrl+O','k5')]
    def cel(v,n):
        so='' if len(v)<3 else f'<small>{v}</small>'
        v='1' if so else v
        return f'<td><span class="s s{v}" title="{n} {[t["vb"],t["va"],t["vc"]][int(v)]}">{["…","✔\ufe0e","–"][int(v)]}</span>{so}</td>'
    linhas=''.join(f'<tr><th scope="row">{g}</th>'+''.join(cel(str(v),n) for v,n in zip(vs,['Fabric','Forge','NeoForge']))+'</tr>' for g,*vs in G)
    m=(len(G)+1)//2
    linhas=[''.join(f'<tr><th scope="row">{g}</th>'+''.join(cel(str(v),n) for v,n in zip(vs,['Fabric','Forge','NeoForge']))+'</tr>' for g,*vs in p) for p in (G[:m],G[m:])]
    tab=''.join(f'<table><thead><tr><th scope="col">Minecraft</th><th scope="col">Fabric</th><th scope="col">Forge</th><th scope="col">NeoForge</th></tr></thead><tbody>{x}</tbody></table>' for x in linhas)
    return f'''<!DOCTYPE html>
<html lang="{TAG[i]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Craftpedia</title><meta name="claude:search" content="Website of the Minecraft mod Craftpedia, in eight languages. Point at blocks and animals in a game scene to see the on-screen box that names them, then watch recordings of recipes, potions, ores and villager trades.">
<meta name="description" content="{html.escape(t['desc'])}"><link rel="canonical" href="{url(i)}">
{''.join(f'<link rel="alternate" hreflang="{TAG[j]}" href="{url(j)}">' for j in range(8))}<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:title" content="Craftpedia"><meta property="og:description" content="{html.escape(t['hero'])}"><meta property="og:image" content="{SITE}a/cartao.jpg"><meta property="og:url" content="{url(i)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{A}a/icone.png"><link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{CSS.replace('url(a/',f'url({A}a/')}
</style><script src="https://the-steel-soul.github.io/kit/more.js" defer></script>
</head><body>
<header><div class="w"><a class="marca" href="#top"><img src="{A}a/icone.png" width="34" height="34" alt=""><b>Craftpedia</b></a>
<nav>{''.join(f'<a href="#{h}">{t[k]}</a>' for h,k in [('look','n1'),('craft','n2'),('find','n3'),('sounds','n6'),('keys','n4'),('versions','n5')])}</nav>
<p class="br">{BR}<span>{t['br']}</span></p><select id="lingua" aria-label="{t['lang']}">{op}</select></div></header>
<main id="top">
<section class="capa"><div class="cena" id="cena"><div class="palco"><img src="{A}a/palco.jpg" width="1280" height="640" alt="" fetchpriority="high">{pts}<i class="mira" id="mira"></i></div>
<div class="hud" id="hud" aria-live="polite"></div>
<div class="barra" role="group" aria-label="{html.escape(t['o_wood'])}, {html.escape(t['o_iron'])}"><button data-p="w" aria-pressed="true" aria-label="{html.escape(t['o_wood'])}"><img src="{A}a/i_wood.png" alt=""></button><button data-p="i" aria-pressed="false" aria-label="{html.escape(t['o_iron'])}"><img src="{A}a/i_iron.png" alt=""></button></div></div>
<div class="w titulo"><h1>Craftpedia</h1><p>{t['hero']}</p>{acoes}<small>{t['hint']}</small></div></section>
<section class="terra" id="look"><div class="w"><div class="lado"><div class="filme"><video src="{A}a/quebra.mp4" poster="{A}a/quebra.jpg" width="960" height="720" muted loop playsinline preload="none"></video></div><div><h2>{t['lh']}</h2><p>{t['lp']}</p></div></div>
<div class="fotos">{hud('vaca',t['l1'])}{hud('broto',t['l2'])}{hud('comp',t['l3'])}{hud('bib',t['l4'])}</div></div></section>
<section class="pedra" id="craft"><div class="w"><div class="lado inv"><div><h2>{t['ch']}</h2><p>{t['cp']}</p></div><div class="filme"><video src="{A}a/busca.mp4" poster="{A}a/busca.jpg" width="840" height="720" muted loop playsinline preload="none"></video></div></div>
<div class="lado"><div class="filme"><video src="{A}a/arvore.mp4" poster="{A}a/arvore.jpg" width="840" height="720" muted loop playsinline preload="none"></video></div><div><h2>{t['th']}</h2><p>{t['tp']}</p></div></div>
<div class="lado inv"><div><h2>{t['qh']}</h2><p>{t['qp']}</p></div><div class="filme"><img src="{A}a/planta.jpg" width="840" height="720" alt="{html.escape(t['qh'])}" loading="lazy" style="width:100%;height:auto;display:block"></div></div></div></section>
<section class="ardosia" id="find"><div class="w"><h2>{t['fh']}</h2><p>{t['fp']}</p><div class="cinco">{fig(A,'minerios',t['f3'],t['f3p'])}{fig(A,'pocoes',t['f1'],t['f1p'])}{fig(A,'drops',t['f2'],t['f2p'])}{fig(A,'aldeoes',t['f4'],t['f4p'])}{fig(A,'bau',t['f5'],t['f5p'])}</div><div class="fotos">{foto('fuel',t['x1'])}{foto('anvil',t['x2'])}{foto('world',t['x3'])}{foto('compost',t['x4'])}</div><p class="mut">{t['real']}</p></div></section>
<section class="terra" id="sounds"><div class="w"><h2>{t['wh']}</h2><p>{t['wp']}</p><div class="ouvir"><div class="filme"><video id="gravado" src="{A}a/sons.mp4" poster="{A}a/sons.jpg" width="960" height="540" controls playsinline preload="none"></video></div><div class="sons">{''.join(f'<button type="button" data-a="{a}" data-b="{b}"><span class="onda" aria-hidden="true">{ONDA[k]}</span><b>{t["w_"+k]}</b></button>' for k,(a,b) in SONS.items())}</div></div>{'<p class="mut">'+t['wn']+'</p>' if AVISO_SOM else ''}</div></section>
<section class="ardosia" id="keys"><div class="w"><h2>{t['kh']}</h2><ul class="teclas">{''.join(f'<li><kbd>{a}</kbd><span>{t[k]}</span></li>' for a,k in teclas)}</ul><p class="mut">{t['ot']}</p>
<h2>{t['sh']}</h2><ul class="simb">{''.join(f'<li><code>{html.escape(a+c)}</code><span>{b}</span></li>' for a,b,c in simb)}</ul><p class="mut">{t['sp']}</p></div></section>
<section class="rocha" id="versions"><div class="w"><h2>{t['vh']}</h2><p>{t['vp']}</p><div class="tabs">{tab}</div><p class="leg"><span class="s s1">✔︎</span>{t['va']}<span class="s s2">–</span>{t['vc']}</p><p class="mut">{t['lf']} {t['ig']} {t['vd']}</p></div></section>
<section class="fundo" id="community"><div class="w"><h2>{t['ct']}</h2><p>{t['cx']}</p><div class="acoes"><a class="bt" href="{PAT}">{t['give']}</a><a class="bt b" href="{YT}">{t['yt']}</a><span class="bt d">{t['ds']}</span><a class="bt b" href="https://the-steel-soul.github.io/{'' if i==0 else l+'/'}">{t['am']}</a></div></div></section></main>
<footer><div class="w"><p class="br">{BR}<span>{t['br']}, The Steel Soul</span></p><small>{t['legal']}</small></div></footer>
<script>const H={json.dumps(H,ensure_ascii=False)},A={json.dumps(A)},LG={json.dumps(l)};
{JS}</script></body></html>'''
for i,l in enumerate(L):
    d=OUT if i==0 else f'{OUT}/{l}';os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(pagina(i))
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n');open(OUT+'/.nojekyll','w').write('')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{"" if j==0 else l+"/"}</loc></url>' for j,l in enumerate(L))+'</urlset>')
