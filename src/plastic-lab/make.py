"""bahni-m profile graphics, two directions (A field notes remix, B plastic lab).
Writes heroA.html heroB.html stackA.html stackB.html; each takes ?theme=light|dark and exposes window.setT(t) for the GIF recorder.
"""
import pathlib, re
HERE = pathlib.Path(__file__).parent
AV = (HERE / "avatar.svg").read_text()
AV = AV[AV.index("<svg"):].replace("<svg ", '<svg class="avatar" ', 1)
def px(name):
    s = (HERE / "px" / f"{name}.svg").read_text()
    return re.sub(r'fill="#[0-9A-Fa-f]{6}"', 'fill="currentColor"', s).replace("<svg ", '<svg class="px" ', 1)
LOGOS = HERE / "logos"
def logo(k): return (LOGOS / f"{k}.svg").read_text().replace("<svg ", '<svg class="lg" ', 1)

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Permanent+Marker&family=Nanum+Pen+Script&family=Doto:wght@800;900&family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&family=Fraunces:opsz,wght@144,900&display=block" rel="stylesheet">'
BOOT = """<script>
const theme = new URLSearchParams(location.search).get('theme') || 'light';
document.documentElement.dataset.theme = theme;
const clamp=x=>x<0?0:x>1?1:x, ease=x=>1-Math.pow(1-clamp(x),3), seg=(t,a,b)=>clamp((t-a)/(b-a));
const back=x=>{x=clamp(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
</script>"""
READY = """<script>
document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))).then(()=>{ if(window.init) init(); setT(window.T_END||99); document.body.dataset.ready=1});
</script>"""

def page(w, h, css, body, js):
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}<script src="rough.js"></script>{BOOT}
<style>@font-face{{font-family:"TSL Lab Serif";src:url("TSLLabSerif-Regular.woff2") format("woff2")}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:transparent}} body{{-webkit-font-smoothing:antialiased}}
#frame{{width:{w}px;height:{h}px;position:relative;overflow:hidden}}
{css}</style></head><body><div id="frame">{body}</div><script>{js}</script>{READY}</body></html>"""

# =====================================================================================================
# A · FIELD NOTES, REMIXED: his old spec-grid + doodle notebook, re-inked with the aibuilders v5 kit
# (Space Grotesk, stabilo highlights, keycaps, red marker) and TSL pixel icons. Cream paper, dot grid.
# =====================================================================================================
A_TOK = """
:root{--paper:#FAF7F0;--win:#FFFFFF;--ink:#272C35;--muted:#6E7380;--rule:rgba(39,44,53,.14);--rule-strong:rgba(39,44,53,.85);--dot:rgba(39,44,53,.13);
 --red:#D92635;--ball:#2F5FD0;--hl-a:#B6F36A;--hl-b:#FF9ECF;--postit:#FBEFB8;--key:#FFFFFF;--key-edge:#272C35;--cob:#2D4BE0;--lime:#CFE86B;--pink:#F4B8D0}
:root[data-theme=dark]{--paper:#16181D;--win:#1C1F26;--ink:#F2F1EC;--muted:#9A9EA8;--rule:rgba(242,241,236,.12);--rule-strong:rgba(242,241,236,.7);--dot:rgba(242,241,236,.12);
 --red:#FF5A66;--ball:#8FA6FF;--key:#22262E;--key-edge:#08090B;--postit:#F6E9B6}
#frame{background:var(--paper);color:var(--ink);font-family:"Space Grotesk",sans-serif}
.dots{position:absolute;inset:0;background-image:radial-gradient(var(--dot) 1.1px,transparent 1.4px);background-size:18px 18px}
.plus{position:absolute;width:13px;height:13px;color:var(--muted)}
.plus::before,.plus::after{content:"";position:absolute;background:currentColor}.plus::before{left:6px;top:0;width:1px;height:13px}.plus::after{top:6px;left:0;height:1px;width:13px}
.lbl{font:500 13px/1 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)} .lbl b{color:var(--ink);font-weight:500}
.bar{position:absolute;left:40px;right:40px;top:26px;display:flex;justify-content:space-between;padding-bottom:12px;border-bottom:1px solid var(--rule-strong)}
.hl{position:relative;white-space:nowrap;z-index:0} :root[data-theme=dark] .hl{color:#15161A} .hl i{position:absolute;left:-6px;right:-6px;top:14%;bottom:6%;border-radius:6px;z-index:-1;transform-origin:left center}
.mk{font-family:"Permanent Marker",cursive;color:var(--red);position:absolute;white-space:nowrap}
.hand{font:400 31px/1 "Nanum Pen Script",cursive;color:var(--ball);position:absolute;white-space:nowrap}
.win{position:absolute;border:1.5px solid var(--rule-strong);background:var(--win)}
.chrome{height:26px;border-bottom:1.5px solid var(--rule-strong);display:flex;align-items:center;justify-content:center;font:500 11px/1 "IBM Plex Mono",monospace;letter-spacing:.16em;color:var(--muted);position:relative}
.chrome::before{content:">_";position:absolute;left:9px;color:var(--ink)} .chrome::after{content:"≡";position:absolute;right:10px;font-size:14px;color:var(--ink)}
.key{background:var(--key);border:2px solid var(--key-edge);border-radius:14px;box-shadow:0 6px 0 var(--key-edge);position:relative}
svg.ink{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
svg.px{width:100%;height:100%;display:block}
.pxb{position:absolute;width:16px;height:16px}
"""

A_HERO_CSS = A_TOK + """
h1{position:absolute;left:40px;top:92px;font-weight:700;font-size:80px;line-height:.98;letter-spacing:-.045em;width:720px}
h1 .l{display:block}
.sub{position:absolute;left:42px;top:372px;font:500 19px/1.45 "Space Grotesk",sans-serif;color:var(--muted);width:600px}
.sub b{color:var(--ink);font-weight:600}
.fig{left:812px;top:78px;width:348px;height:300px}
.fig .body{position:absolute;inset:26px 0 0 0;background-image:radial-gradient(var(--dot) 1.1px,transparent 1.4px);background-size:16px 16px}
svg.avatar{position:absolute;left:50%;top:54%;width:250px;height:250px;transform:translate(-50%,-50%);color:var(--ink)}
.flow{position:absolute;left:40px;right:40px;top:462px;height:100px;display:flex;align-items:center;justify-content:space-between}
.k{width:228px;height:86px;display:flex;align-items:center;gap:14px;padding:0 16px}
.k .ic{width:40px;height:40px;flex:none;color:var(--ink)}
.k .d{font:900 27px/1 "Doto",monospace;letter-spacing:.02em}
.k .s{font:500 12px/1.2 "IBM Plex Mono",monospace;color:var(--muted);margin-top:7px;letter-spacing:.02em}
.post{width:228px;height:96px;background:var(--postit);color:#1b1b1b;transform:rotate(-3deg);box-shadow:0 14px 18px -12px rgba(0,0,0,.5);padding:12px 16px;position:relative}
.post .t{font:400 42px/1 "Nanum Pen Script",cursive;white-space:nowrap}
.post .s{font:500 12px/1 "IBM Plex Mono",monospace;margin-top:8px;opacity:.7}
.post .tape{position:absolute;top:-11px;left:70px;width:78px;height:22px;background:rgba(255,255,255,.55);transform:rotate(3deg)}
.gap{flex:1;height:80px}
"""
A_HERO_BODY = f"""
<div class="dots"></div>
<span class="plus" style="left:12px;top:12px"></span><span class="plus" style="right:12px;top:12px"></span>
<span class="plus" style="left:12px;bottom:12px"></span><span class="plus" style="right:12px;bottom:12px"></span>
<div class="bar lbl"><span>/ <b>bahni-m</b> &nbsp;·&nbsp; field notes</span><span>Bogor, ID &nbsp;·&nbsp; UTC+7</span></div>
<h1><span class="l">I build <span class="hl" id="w1"><i style="background:var(--hl-a)"></i>AI agents</span></span><span class="l">that bring in</span><span class="l"><span class="hl" id="w2"><i style="background:var(--hl-b)"></i>customers.</span></span></h1>
<div class="mk" id="mk" style="left:470px;top:330px;font-size:24px;transform:rotate(-4deg)">done for you</div>
<p class="sub" id="sub">One agent, one job. I set it up with you, then tune it on your <b>real chats and leads</b>.</p>
<div class="win fig" id="fig"><div class="chrome">[ FIG. 1 ]</div><div class="body"></div>{AV}</div>
<span class="pxb" style="left:1144px;top:62px;background:var(--cob)"></span><span class="pxb" style="left:1160px;top:62px;background:var(--lime)"></span><span class="pxb" style="left:1160px;top:46px;background:var(--pink)"></span>
<span class="pxb" style="left:796px;top:378px;background:var(--lime)"></span><span class="pxb" style="left:780px;top:394px;background:var(--cob)"></span>
<img id="sapa" src="sapa/face-hello.webp" style="position:absolute;left:1088px;top:300px;width:104px;filter:drop-shadow(0 10px 10px rgba(0,0,0,.25))"><div class="hand" id="n-me" style="left:812px;top:398px">that's me, the human gate</div>
<div class="flow">
  <div class="key k" id="k1"><div class="ic">{px('spark')}</div><div><div class="d">FIND</div><div class="s">leads on Threads</div></div></div><div class="gap" id="g1"></div>
  <div class="key k" id="k2"><div class="ic">{px('chat')}</div><div><div class="d">REPLY</div><div class="s">comments · WhatsApp</div></div></div><div class="gap" id="g2"></div>
  <div class="post" id="post"><div class="tape"></div><div class="t">you approve ✓</div><div class="s">a person signs off</div></div><div class="gap" id="g3"></div>
  <div class="key k" id="k3"><div class="ic">{px('check')}</div><div><div class="d">BOOKED</div><div class="s">slot + CRM recap</div></div></div>
</div>
<svg class="ink" id="ink"></svg>"""
A_HERO_JS = """
window.T_END=6.6; let parts=[];
function init(){
  const css=getComputedStyle(document.documentElement), v=k=>css.getPropertyValue(k).trim();
  const svg=document.getElementById('ink'), rc=rough.svg(svg), F=document.getElementById('frame').getBoundingClientRect();
  const box=id=>{const r=document.getElementById(id).getBoundingClientRect();return {x:r.left-F.left,y:r.top-F.top,w:r.width,h:r.height}};
  const grp=(nodes,a,b)=>{const g=document.createElementNS('http://www.w3.org/2000/svg','g');nodes.forEach(n=>g.appendChild(n));svg.appendChild(g);parts.push({g,a,b})};
  const arrow=(p,color,seed,w=2)=>{const [s,c,e]=p;const ang=Math.atan2(e[1]-c[1],e[0]-c[0]),L=12;
    return [rc.path(`M ${s[0]} ${s[1]} Q ${c[0]} ${c[1]} ${e[0]} ${e[1]}`,{stroke:color,strokeWidth:w,roughness:.9,seed}),
            rc.linearPath([[e[0]-L*Math.cos(ang-.5),e[1]-L*Math.sin(ang-.5)],[e[0],e[1]],[e[0]-L*Math.cos(ang+.5),e[1]-L*Math.sin(ang+.5)]],{stroke:color,strokeWidth:w,roughness:.6,seed:seed+1})]};
  const c=box('w2'); grp([rc.ellipse(c.x+c.w/2,c.y+c.h/2+4,c.w+46,c.h+16,{stroke:v('--red'),strokeWidth:3.4,roughness:1.5,bowing:1.4,seed:7})],1.5,2.1);
  const m=box('mk'); grp(arrow([[m.x-8,m.y+14],[m.x-40,m.y+4],[c.x+c.w+18,c.y+c.h-6]],v('--red'),5,2.6),2.1,2.4);
  [['g1',2,3.0],['g2',5,3.35],['g3',9,3.7]].forEach(([id,seed,t])=>{const g=box(id),cy=g.y+g.h/2;grp(arrow([[g.x+8,cy+4],[g.x+g.w/2,cy-14],[g.x+g.w-10,cy]],v('--ink'),seed),t,t+.3)});
  const n=box('n-me'); grp(arrow([[n.x+20,n.y+n.h+6],[n.x-30,n.y+n.h+40],[n.x-148,n.y+64]],v('--ball'),11),4.9,5.3);
  grp([rc.path('M 735 112 l 9 -20 l 7 22 l 20 -5 l -16 13 l 11 18 l -18 -9 l -13 16 l 2 -20 l -18 -5 z',{stroke:v('--red'),strokeWidth:2.2,roughness:1.3,seed:21})],2.4,2.9);
  parts.forEach(p=>{p.paths=[...p.g.querySelectorAll('path')].map(x=>{const L=x.getTotalLength();x.style.strokeDasharray=L;return {x,L}});p.total=p.paths.reduce((s,q)=>s+q.L,0)});
}
function setT(t){
  const hl=[['w1',.5,1.0],['w2',.9,1.4]]; hl.forEach(([id,a,b])=>document.querySelector('#'+id+' i').style.transform=`scaleX(${ease(seg(t,a,b))})`);
  [['k1',2.8],['k2',3.15],['post',3.5],['k3',3.85]].forEach(([id,a])=>{const e=document.getElementById(id),k=seg(t,a,a+.35);
     const press=k>0&&k<1?Math.sin(k*Math.PI)*6:0; const base=id==='post'?'rotate(-3deg) ':''; e.style.transform=base+`translateY(${press}px)`; if(id!=='post') e.style.boxShadow=`0 ${6-press}px 0 var(--key-edge)`;});
  {const k=seg(t,5.3,5.8),b=back(k),e=document.getElementById('sapa');e.style.opacity=clamp(k*3);e.style.transform=`translateY(${(1-b)*30}px) rotate(${8-8*b}deg) scale(${.8+.2*b})`;}
  document.getElementById('mk').style.clipPath=`inset(-20px ${100-seg(t,1.9,2.3)*100}% -20px -20px)`;
  document.getElementById('n-me').style.clipPath=`inset(-20px ${100-seg(t,4.3,4.9)*100}% -20px -20px)`;
  for(const p of parts){let left=ease(seg(t,p.a,p.b))*p.total;for(const {x,L} of p.paths){const d=Math.min(L,Math.max(0,left));x.style.strokeDashoffset=L-d;left-=L}}
}"""

# =====================================================================================================
# B · PLASTIC LAB: TSL (paper/ink, cobalt, pixel serif, pixel blocks) + Sapa (3D balloon bubbles, yellow bar)
# =====================================================================================================
B_TOK = """
:root{--bg:#F6F4EE;--card:#FFFFFF;--fg:#15161A;--mut:#4B4E57;--line:rgba(21,22,26,.12);--cob:#2D4BE0;--cobt:#2D4BE0;--lime:#CFE86B;--pink:#F4B8D0;--butter:#F5D36B;--y:#FFC629;--shadow:rgba(21,22,26,.14)}
:root[data-theme=dark]{--bg:#0E0F12;--card:#16181D;--fg:#F2F1EC;--mut:#C7CAD2;--line:#262932;--cobt:#6F86FF;--shadow:rgba(0,0,0,.5)}
#frame{background:var(--bg);color:var(--fg);font-family:Inter,sans-serif}
.pb{position:absolute;width:20px;height:20px}
.chip{position:absolute;display:flex;align-items:center;gap:10px;border:1px solid var(--line);background:var(--card);border-radius:8px;padding:7px 12px 7px 7px;font:500 13px/1 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.chip b{color:var(--fg);font-weight:500}
svg.px{width:100%;height:100%;display:block}
"""
B_HERO_CSS = B_TOK + """
.chip .av{width:30px;height:30px;border-radius:6px;background:var(--butter);overflow:hidden;position:relative}
.chip .av svg{position:absolute;left:-4px;top:-1px;width:38px;height:38px;color:#15161A}
h1{position:absolute;left:56px;top:116px;font-weight:800;font-size:72px;line-height:1.02;letter-spacing:-.045em;width:640px}
h1 .l{display:block;white-space:nowrap}
.pxw{font-family:"TSL Lab Serif",Georgia,serif;font-weight:400;font-size:.96em;letter-spacing:-.04em;color:var(--cobt)}
.bar{position:relative;z-index:0;white-space:nowrap;color:#15161A} .bar i{position:absolute;left:-10px;right:-8px;bottom:-2%;top:12%;background:var(--y);z-index:-1;transform-origin:left;border-radius:4px}
.pxw{position:relative}.caret{position:absolute;right:-.12em;top:.12em;width:.08em;height:.78em;background:var(--cobt)}
.sub{position:absolute;left:58px;top:404px;font:500 20px/1.45 Inter,sans-serif;color:var(--mut);width:560px}
.sub b{color:var(--fg);font-weight:600}
.row{position:absolute;left:56px;top:492px;display:flex;gap:10px}
.pill{display:flex;align-items:center;gap:8px;height:40px;padding:0 14px 0 8px;border-radius:8px;background:var(--card);border:1px solid var(--line);font:600 15px/1 Inter,sans-serif;box-shadow:0 2px 0 var(--line)}
.pill .ic{width:26px;height:26px;border-radius:5px;padding:4px;color:#15161A}
.stage{position:absolute;left:720px;top:40px;width:460px;height:520px}
.obj{position:absolute;filter:drop-shadow(0 22px 22px var(--shadow))}
.note{position:absolute;display:flex;align-items:center;gap:10px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px 10px 10px;font:600 15px/1.2 Inter,sans-serif;box-shadow:0 10px 24px -8px var(--shadow);white-space:nowrap}
.note .ic{width:30px;height:30px;border-radius:6px;padding:5px;color:#15161A;flex:none}
.note small{display:block;font:500 11px/1 "JetBrains Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:4px}
"""
PB = ""
for x, y, c in [(1140,0,'cob'),(1160,0,'cob'),(1180,0,'cob'),(1160,20,'cob'),(1180,20,'lime'),(1120,20,'pink'),(1180,40,'cob'),(1140,40,'butter'),
                (0,580,'cob'),(20,580,'cob'),(0,560,'cob'),(40,580,'lime'),(20,540,'pink'),(60,560,'butter')]:
    PB += f'<span class="pb" data-pb style="left:{x}px;top:{y}px;background:var(--{c})"></span>'
B_HERO_BODY = f"""{PB}
<div class="chip" style="left:56px;top:48px"><span class="av">{AV}</span><span><b>Bahni M</b> &nbsp;·&nbsp; Bogor, ID</span></div>
<h1><span class="l">AI agents that</span><span class="l">bring in <span class="pxw"><span id="pxw">customers</span><span class="caret" id="caret"></span></span>,</span><span class="l"><span class="bar" id="bar"><i></i>done for you.</span></span></h1>
<p class="sub" id="sub">One agent, one job. <b>A person on your team approves</b> what matters.</p>
<div class="row" id="row">
  <span class="pill"><span class="ic" style="background:var(--lime)">{px('spark')}</span>Content</span>
  <span class="pill"><span class="ic" style="background:var(--butter)">{px('chat')}</span>WhatsApp</span>
  <span class="pill"><span class="ic" style="background:var(--pink)">{px('group')}</span>Community</span>
  <span class="pill"><span class="ic" style="background:var(--lime)">{px('up')}</span>Outreach</span>
</div>
<div class="stage">
  <img class="obj" id="o1" src="sapa/bubble-yellow.webp" style="left:90px;top:84px;width:300px">
  <img class="obj" id="o2" src="sapa/face-hello.webp" style="left:170px;top:220px;width:290px">
  <img class="obj" id="o3" src="sapa/bubble-ink.webp" style="left:40px;top:420px;width:110px">
  <div id="hn" style="position:absolute;left:-250px;top:-4px;font:400 30px/1 'Nanum Pen Script',cursive;color:var(--cobt);white-space:nowrap;transform:rotate(-3deg)">you stay the human gate</div><svg id="ha" style="position:absolute;left:-60px;top:22px;overflow:visible" width="40" height="40"><path d="M2 10 Q 20 4 30 26" fill="none" stroke="var(--cobt)" stroke-width="2.2" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><path d="M22 22 L30 27 L32 17" fill="none" stroke="var(--cobt)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg><div class="note" id="n1" style="left:-30px;top:20px"><span class="ic" style="background:var(--lime)">{px('chat')}</span><span><small>comment reply</small>Draft ready · approve?</span></div>
  <div class="note" id="n2" style="left:-60px;top:280px"><span class="ic" style="background:var(--butter)">{px('check')}</span><span><small>WhatsApp booking</small>Slot taken · logged</span></div>
</div>"""
B_HERO_JS = """
window.T_END=6.2;
function pop(id,a,dur=.5,from=24){const e=document.getElementById(id),k=seg(window.__t,a,a+dur),b=back(k);
  e.style.opacity=clamp(k*3); e.style.transform=`translateY(${(1-b)*from}px) scale(${.85+.15*b})`;}
function setT(t){ window.__t=t;
  pop('o1',.2,.6,60); pop('o2',.55,.6,80); pop('o3',.9,.5,40);
  // gentle squash on the face bubble after landing
  const s=seg(t,1.15,1.6); if(s>0&&s<1){const q=Math.sin(s*Math.PI)*.06;document.getElementById('o2').style.transform=`scale(${1+q},${1-q})`}
  // headline: pixel word types in, yellow bar swipes
  const w='customers', n=Math.round(seg(t,1.2,2.1)*w.length); document.getElementById('pxw').textContent=w.slice(0,Math.max(n,0)) ;
  document.getElementById('pxw').style.visibility=n?'visible':'hidden';
  document.getElementById('caret').style.opacity=(t<2.1||(t<3.4&&Math.floor(t*2.5)%2===0))?1:0;
  const bk=ease(seg(t,2.2,2.7)), bb=document.getElementById('bar'); bb.style.opacity=bk; bb.style.display='inline-block'; bb.style.transform=`translateX(${(1-bk)*-24}px)`;
  pop('n1',3.0,.45,16); pop('n2',3.6,.45,16);
  document.getElementById('hn').style.clipPath=`inset(-20px ${100-seg(t,4.6,5.2)*100}% -20px -20px)`;
  document.querySelectorAll('#ha path').forEach((p,i)=>p.style.strokeDashoffset=1-ease(seg(t,5.2+i*.25,5.45+i*.25)));
  const r=document.getElementById('row'); r.style.opacity=clamp(seg(t,4.1,4.6)); r.style.transform=`translateY(${(1-ease(seg(t,4.1,4.6)))*10}px)`;
  document.querySelectorAll('[data-pb]').forEach((e,i)=>{const on=seg(t,.1+i*.12,.2+i*.12); e.style.opacity=on});
}"""

# ---------------- stack strips (8 official logos) ----------------
STACK = [("claude-icon","Claude Code"),("cloudflare-icon","Workers · D1"),("nuxt-icon","Nuxt"),("vue","Vue"),
         ("typescript-icon","TypeScript"),("python","Python"),("playwright","Playwright"),("git-icon","git + cron")]
A_STACK_CSS = A_TOK + """
.cells{position:absolute;left:40px;right:40px;top:86px;display:grid;grid-template-columns:repeat(8,1fr);gap:14px}
.cell{height:126px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.cell svg.lg{height:46px;width:56px}
.cell span{font:500 13px/1 "IBM Plex Mono",monospace;color:var(--muted);white-space:nowrap}
:root[data-theme=dark] .gitw{filter:none}
"""
A_STACK_BODY = """<div class="dots"></div>
<span class="plus" style="left:12px;top:12px"></span><span class="plus" style="right:12px;top:12px"></span>
<span class="plus" style="left:12px;bottom:12px"></span><span class="plus" style="right:12px;bottom:12px"></span>
<div class="bar lbl"><span>/ <b>stack</b> &nbsp;·&nbsp; [ fig. 4 ]</span><span>what I reach for daily</span></div>
<div class="cells">""" + "".join(f'<div class="key cell" id="c{i}">{logo(k)}<span>{t}</span></div>' for i,(k,t) in enumerate(STACK)) + """</div>
<div class="hand" id="note" style="right:150px;top:230px">cron + git = my job queue</div>
<svg class="ink" id="ink"></svg>"""
A_STACK_JS = """
function init(){const css=getComputedStyle(document.documentElement),v=k=>css.getPropertyValue(k).trim();
 const svg=document.getElementById('ink'),rc=rough.svg(svg),F=document.getElementById('frame').getBoundingClientRect();
 const b=document.querySelector('#c0 svg').getBoundingClientRect();
 svg.appendChild(rc.ellipse(b.left-F.left+b.width/2,b.top-F.top+b.height/2,b.width+34,b.height+30,{stroke:v('--red'),strokeWidth:3,roughness:1.5,bowing:1.2,seed:4}));
 const g=document.getElementById('c7').getBoundingClientRect(),n=document.getElementById('note').getBoundingClientRect();
 const s=[n.right-F.left+8,n.top-F.top+18],e=[g.left-F.left+g.width/2+30,g.bottom-F.top+10],c=[e[0]+30,s[1]+6];
 svg.appendChild(rc.path(`M ${s[0]} ${s[1]} Q ${c[0]} ${c[1]} ${e[0]} ${e[1]}`,{stroke:v('--ball'),strokeWidth:2,roughness:.9,seed:3}));
 const ang=Math.atan2(e[1]-c[1],e[0]-c[0]),L=12;svg.appendChild(rc.linearPath([[e[0]-L*Math.cos(ang-.5),e[1]-L*Math.sin(ang-.5)],e,[e[0]-L*Math.cos(ang+.5),e[1]-L*Math.sin(ang+.5)]],{stroke:v('--ball'),strokeWidth:2,roughness:.6,seed:5}));}
function setT(t){}"""

B_STACK_CSS = B_TOK + """
.hd{position:absolute;left:48px;top:34px;font:800 34px/1 Inter,sans-serif;letter-spacing:-.035em}
.hd .pxw{font-family:"TSL Lab Serif",Georgia,serif;font-weight:400;font-size:1.18em;color:var(--cobt);letter-spacing:0}
.tag{position:absolute;right:48px;top:44px;font:500 13px/1 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.cells{position:absolute;left:48px;right:48px;top:96px;display:grid;grid-template-columns:repeat(7,1fr);grid-auto-rows:128px;gap:12px}
.cell{background:var(--card);border:1px solid var(--line);border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;box-shadow:0 10px 22px -14px var(--shadow)}
.cell.w2{grid-column:span 2}
.cell .lgs{display:flex;gap:12px;align-items:center;height:48px}
.cell svg.lg{height:46px;width:54px} .cell img.app{width:48px;height:48px;border-radius:11px} :root[data-theme=dark] .cell img.app{box-shadow:0 0 0 1px rgba(242,241,236,.22)}
.cell span.t{font:600 15px/1 Inter,sans-serif;white-space:nowrap}
:root[data-theme=dark] .mono path{fill:#F2F1EC}
.cell.hero{background:var(--cob);border-color:var(--cob)} .cell.hero span.t{color:#fff}
.cell.hero .halo{width:64px;height:64px;margin:-8px 0;border-radius:14px;background:#F6F4EE;display:flex;align-items:center;justify-content:center}
"""
def tile(logos, label, cls=""):
    inner = "".join(l if l.startswith("<img") else (logo(l) if not l.startswith("mono:") else logo(l[5:]).replace('class="lg"','class="lg mono"')) for l in logos)
    if "hero" in cls: inner = f'<span class="halo">{inner}</span>'
    else: inner = f'<span class="lgs">{inner}</span>'
    return f'<div class="cell {cls}">{inner}<span class="t">{label}</span></div>'
STACK2 = [(["claude-icon"],"Claude Code","hero"),(['<img class="app" src="seira.png" alt="">'],"Seira",""),(["mono:openai-icon"],"Codex",""),
          (["cloudflare-icon"],"Cloudflare · Workers · D1 · R2 · Email","w2"),(["mono:github-icon"],"GitHub",""),(["mono:linear-icon"],"Linear",""),
          (["slack-icon"],"Slack",""),(["whatsapp-icon"],"WhatsApp",""),(["composio"],"Composio",""),(["typescript-icon"],"TypeScript",""),
          (["nuxt-icon","vue"],"Nuxt · Vue",""),(["python"],"Python",""),(["playwright"],"Playwright","")]
B_STACK_BODY = """
<span class="pb" style="left:1160px;top:0;background:var(--cob)"></span><span class="pb" style="left:1180px;top:0;background:var(--cob)"></span><span class="pb" style="left:1180px;top:20px;background:var(--lime)"></span><span class="pb" style="left:1140px;top:0;background:var(--pink)"></span>
<span class="pb" style="left:0;top:368px;background:var(--cob)"></span><span class="pb" style="left:20px;top:368px;background:var(--butter)"></span><span class="pb" style="left:0;top:348px;background:var(--lime)"></span>
<div class="hd">The stack I use <span class="pxw">daily</span></div><div class="tag">/ stack · 13 tools</div>
<div class="cells">""" + "".join(tile(*t) for t in STACK2) + "</div>"
B_STACK_JS = "function setT(t){}"

for name, (w, h, css, body, js) in {
    "heroA": (1200, 600, A_HERO_CSS, A_HERO_BODY, A_HERO_JS),
    "heroB": (1200, 600, B_HERO_CSS, B_HERO_BODY, B_HERO_JS),
    "stackA": (1200, 270, A_STACK_CSS, A_STACK_BODY, A_STACK_JS),
    "stackB": (1200, 388, B_STACK_CSS, B_STACK_BODY, B_STACK_JS),
}.items():
    (HERE / f"{name}.html").write_text(page(w, h, css, body, js))
print("ok")

# ---------------- whole-page pieces: CTA buttons, section headers, stats ----------------
STATS = [("2019","first AI product shipped"),("15+","MVPs in 12 months"),("1M+","contents tagged"),("−90%","account hijacking")]
EXTRA = {}
# A: keycap buttons
for key, label, primary, w in [("book","Book a 15-min fit call →",True,520),("pricing","Pricing",False,220),("work","Setups so far",False,300)]:
    css = A_TOK + f"""#frame{{background:transparent}}
.key{{position:absolute;left:4px;top:4px;right:4px;bottom:12px;display:flex;align-items:center;justify-content:center;gap:12px;font:700 26px/1 "Space Grotesk",sans-serif;letter-spacing:-.01em;{'background:var(--hl-a);color:#15161A;border-color:#15161A;box-shadow:0 6px 0 #15161A' if primary else ''}}}
.key .ic{{width:26px;height:26px}}"""
    body = f'<div class="key">{"<span class=ic>"+px("meetup")+"</span>" if primary else ""}{label}</div>'
    EXTRA[f"ctaA-{key}"] = (w, 84, css, body, "function setT(t){}")
for key, title, sub in [("hire","hire me","one AI agent for one customer-acquisition job"),("building","building","founder · co-founder · contributor"),("tools","open tools","for people who work with agents")]:
    css = A_TOK + """#frame{background:transparent}
.h{position:absolute;left:4px;top:18px;display:flex;align-items:baseline;gap:18px}
.h b{font:900 44px/1 "Doto",monospace;letter-spacing:.02em}
.h span{font:500 15px/1 "IBM Plex Mono",monospace;color:var(--muted);letter-spacing:.04em}
.rule{position:absolute;left:4px;right:4px;top:78px;border-top:1.5px solid var(--rule-strong)}
.mk{font-size:22px;right:10px;top:22px;transform:rotate(-3deg)}"""
    note = {"hire":"done for you","building":"run with agents","tools":"free, open source"}[key]
    body = f'<div class="h"><b>/ {title.upper()}</b><span>{sub}</span></div><div class="rule"></div><div class="mk">{note}</div>'
    EXTRA[f"hA-{key}"] = (1200, 96, css, body, "function setT(t){}")
A_STATS_CSS = A_TOK + """
.cells{position:absolute;left:40px;right:40px;top:86px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.cell{height:150px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between}
.cell b{font:900 60px/1 "Doto",monospace}
.cell span{font:500 15px/1.2 "IBM Plex Mono",monospace;color:var(--muted)}"""
EXTRA["statsA"] = (1200, 300, A_STATS_CSS, """<div class="dots"></div>
<span class="plus" style="left:12px;top:12px"></span><span class="plus" style="right:12px;top:12px"></span>
<span class="plus" style="left:12px;bottom:12px"></span><span class="plus" style="right:12px;bottom:12px"></span>
<div class="bar lbl"><span>/ <b>before this</b> &nbsp;·&nbsp; [ fig. 5 ]</span><span>enterprise · martech · govtech · travel · mobility</span></div>
<div class="cells">""" + "".join(f'<div class="key cell" id="s{i}"><b>{n}</b><span>{t}</span></div>' for i,(n,t) in enumerate(STATS)) + """</div>
<div class="hand" id="note" style="left:470px;top:256px">AI PM, before agents were cool</div><svg class="ink" id="ink"></svg>""", """
function init(){const css=getComputedStyle(document.documentElement),v=k=>css.getPropertyValue(k).trim();
 const svg=document.getElementById('ink'),rc=rough.svg(svg),F=document.getElementById('frame').getBoundingClientRect();
 const b=document.querySelector('#s1 b').getBoundingClientRect();
 svg.appendChild(rc.ellipse(b.left-F.left+b.width/2,b.top-F.top+b.height/2,b.width+40,b.height+26,{stroke:v('--red'),strokeWidth:3,roughness:1.5,bowing:1.2,seed:4}));
 const n=document.getElementById('note').getBoundingClientRect(),s=[n.left-F.left-8,n.top-F.top+20],e=[b.left-F.left+40,b.bottom-F.top+52],c=[e[0]-10,s[1]+4];
 svg.appendChild(rc.path(`M ${s[0]} ${s[1]} Q ${c[0]} ${c[1]} ${e[0]} ${e[1]}`,{stroke:v('--ball'),strokeWidth:2,roughness:.9,seed:3}));
 const ang=Math.atan2(e[1]-c[1],e[0]-c[0]),L=12;svg.appendChild(rc.linearPath([[e[0]-L*Math.cos(ang-.5),e[1]-L*Math.sin(ang-.5)],e,[e[0]-L*Math.cos(ang+.5),e[1]-L*Math.sin(ang+.5)]],{stroke:v('--ball'),strokeWidth:2,roughness:.6,seed:5}));}
function setT(t){}""")

# B: Sapa pill CTA + TSL buttons
for key, label, primary, w in [("book","Book a 15-min fit call →",True,500),("pricing","Pricing",False,200),("work","Setups so far",False,280)]:
    css = B_TOK + f"""#frame{{background:transparent}}
.b{{position:absolute;inset:6px 6px 10px;border-radius:999px;display:flex;align-items:center;justify-content:center;font:700 26px/1 Inter,sans-serif;letter-spacing:-.02em;
 {'background:var(--y);color:#15161A;box-shadow:0 8px 18px -8px rgba(255,198,41,.7)' if primary else 'background:var(--card);border:1.5px solid var(--line);color:var(--fg)'}}}"""
    EXTRA[f"ctaB-{key}"] = (w, 84, css, f'<div class="b">{label}</div>', "function setT(t){}")
for key, title, word, ic, c in [("hire","Hire me for","one job","agent","lime"),("building","What I'm","building","pack","pink"),("tools","Open","tools","spark","butter")]:
    css = B_TOK + """#frame{background:transparent}
.h{position:absolute;left:4px;top:16px;display:flex;align-items:center;gap:16px;font:800 40px/1 Inter,sans-serif;letter-spacing:-.035em}
.h .ic{width:52px;height:52px;border-radius:10px;padding:9px;color:#15161A}
.pxw{font-family:"TSL Lab Serif",Georgia,serif;font-weight:400;font-size:1.06em;color:var(--cobt);letter-spacing:-.03em}"""
    EXTRA[f"hB-{key}"] = (1200, 84, css, f'<div class="h"><span class="ic" style="background:var(--{c})">{px(ic)}</span><span>{title} <span class="pxw">{word}</span></span></div>', "function setT(t){}")
B_STATS_CSS = B_TOK + """
.hd{position:absolute;left:48px;top:34px;font:800 34px/1 Inter,sans-serif;letter-spacing:-.035em}
.hd .pxw{font-family:"TSL Lab Serif",Georgia,serif;font-weight:400;font-size:1.06em;color:var(--cobt);letter-spacing:-.03em}
.tag{position:absolute;right:48px;top:44px;font:500 13px/1 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.cells{position:absolute;left:48px;right:48px;top:100px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.cell{height:150px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 10px 22px -14px var(--shadow)}
.cell b{font:800 58px/1 Inter,sans-serif;letter-spacing:-.04em}
.cell span{font:500 16px/1.2 Inter,sans-serif;color:var(--mut)}
.cell.hi{background:var(--lime);border-color:var(--lime)} .cell.hi b,.cell.hi span{color:#15161A}"""
EXTRA["statsB"] = (1200, 290, B_STATS_CSS, """
<span class="pb" style="left:1160px;top:0;background:var(--cob)"></span><span class="pb" style="left:1180px;top:0;background:var(--cob)"></span><span class="pb" style="left:1180px;top:20px;background:var(--pink)"></span>
<div class="hd">Before agents: <span class="pxw">AI products</span></div><div class="tag">enterprise · martech · govtech · travel · mobility</div>
<div class="cells">""" + "".join(f'<div class="cell{" hi" if i==1 else ""}"><b>{n}</b><span>{t}</span></div>' for i,(n,t) in enumerate(STATS)) + "</div>", "function setT(t){}")

for name, (w, h, css, body, js) in EXTRA.items():
    (HERE / f"{name}.html").write_text(page(w, h, css, body, js))
(HERE / "extra.txt").write_text("\n".join(f"{n} {v[0]} {v[1]}" for n, v in EXTRA.items()))
print("extra ok", len(EXTRA))
