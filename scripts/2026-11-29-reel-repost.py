#!/usr/bin/env python3
"""2026-11-29 REPOST (new music, beat-retimed) of the 28 Nov Reel — "Two clocks, one container": demurrage vs detention (EN, ~21.3 s).

Art direction "Dial & Gate": bright cool-mint editorial infographic built around ONE analogue dial (the demurrage/detention
clock) that ticks once per musical beat, and a flat container that physically travels out of a terminal gate (match-cut
camera pan). Scenes flip polarity: light mint -> deep pine (free-time timeline) -> orange end card via an iris from the dial.
Palette (new): mint-grey #E6EFEC, pine #0D2B28, signal orange #FF5B2B, mint #8FE3C6, line #B9CEC9.
Type (new): Bricolage Grotesque 800/600 + Instrument Serif italic.
Motion: per-line masked slide-ups, spring-ticking dial hand (30 deg per beat), stroke-drawn terminal, spring container drop,
  camera pan with the container leaving the gate (inOutCubic), horizontal blind shutter into the dark scene, stepped playhead,
  circular iris from the dial centre into the orange end card. All scene cuts are on beats of the real track (fit grid).
Music (repost): Scott Buckley "Origami" (CC BY 4.0), segment from 8.777 s of the track; pulse 0.4 s, bar 2.801 s (7 pulses).
  Visual beat T = 0.8 s (every 2nd pulse); scene cuts moved to bar lines 2.8/8.4/14.0/19.6 s (= B(3.5/10.5/17.5/24.5)),
  so cut 1 = A section (crash + hats) and cut 3 = B section (bass drop). Visuals otherwise identical to 28 Nov.
Facts: Maersk "What is demurrage and detention in shipping for buyers?" (maersk.com, fetched 28 Nov 2026) and Maersk Line Ltd
  terms for detention & demurrage (terms.maersklinelimited.com/dnd): demurrage = full container inside terminal/port/depot beyond
  free time (import: from discharge until gate-out); detention = container held outside terminal beyond free time (import:
  gate-out until empty gate-in); free time varies by port/carrier/contract.
No people, flags, maps or politics. Safe zones: text y 240-1590, x 72-940.
"""
import os, sys, json, subprocess, time
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature
OUT = os.path.join(ROOT, "posts", "2026-11-29", "reel-repost")
WORK = "/tmp/reel29"
BEAT = 0.8; DUR = 25.2
SLUG = "2026-11-29-reel-demurrage-detention-en-repost"

CONT = '''<svg viewBox="0 0 300 130" width="300" height="130"><rect x="0" y="0" width="300" height="130" rx="7" fill="#FF5B2B"/>
%s<rect x="0" y="0" width="300" height="12" rx="6" fill="#E8431A"/><rect x="0" y="118" width="300" height="12" rx="6" fill="#E8431A"/>
<rect x="6" y="6" width="14" height="14" rx="2" fill="#0D2B28"/><rect x="280" y="6" width="14" height="14" rx="2" fill="#0D2B28"/>
<rect x="6" y="110" width="14" height="14" rx="2" fill="#0D2B28"/><rect x="280" y="110" width="14" height="14" rx="2" fill="#0D2B28"/></svg>''' % "".join(
    f'<rect x="{30+i*28}" y="16" width="9" height="98" rx="3" fill="#E8431A"/>' for i in range(9))
TICKS = "".join(f'<line x1="0" y1="-{93 if i%5==0 else 94}" x2="0" y2="-{82 if i%5==0 else 89}" stroke="var(--dc)" stroke-width="{3.4 if i%5==0 else 1.4}" transform="rotate({i*6})"/>' for i in range(60))

def html():
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@font-face{{font-family:BG;src:local('Bricolage Grotesque');font-weight:200 800}}
:root{{--mint:#E6EFEC;--pine:#0D2B28;--or:#FF5B2B;--mg:#8FE3C6;--ln:#B9CEC9;--dc:#0D2B28}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--mint);font-family:'Bricolage Grotesque',sans-serif;color:var(--pine)}}
.abs{{position:absolute}}
.ln{{overflow:hidden;padding:0 0 .16em;margin-bottom:-.16em}} .ln>span{{display:block;will-change:transform}}
.h{{font-weight:800;letter-spacing:-.035em;line-height:.92}}
.serif{{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;letter-spacing:-.01em}}
.lab{{font-weight:700;font-size:26px;letter-spacing:.18em;text-transform:uppercase}}
.body{{font-weight:500;font-size:46px;line-height:1.16;letter-spacing:-.015em}}
.small{{font-weight:600;font-size:28px;letter-spacing:.02em;opacity:.7}}
#bg{{inset:0;background:var(--mint)}}
#dark{{inset:0;background:var(--pine);opacity:0}}
#dial{{left:0;top:0;width:200px;height:200px;transform-origin:0 0}}
#dial svg{{overflow:visible;display:block}}
#world{{left:0;top:0;width:3000px;height:1920px}}
#cont{{left:0;top:0;width:300px;height:130px}}
#blinds div{{position:absolute;left:0;width:1080px;background:var(--pine);height:0}}
#end{{inset:0;background:var(--or);clip-path:circle(0px at 895px 320px)}}
#meter div{{position:absolute;top:0;width:19px;height:6px;border-radius:3px;background:var(--ln)}}
.bar{{height:110px;border-radius:16px}}
.lw-sig{{--lw-sig-h:92px;--lw-ink:#0D2B28;--lw-seal:#0D2B28}}
__MARK__
</style></head><body>
<div id="bg" class="abs"></div><div id="dark" class="abs"></div>

<div id="brand" class="abs lab" style="left:72px;top:250px;font-size:22px;opacity:.75">Trade notes · Linkwin</div>

<!-- hook -->
<div id="hook" class="abs" style="z-index:5;left:72px;top:500px;width:900px">
 <div class="ln h" style="font-size:236px"><span id="h1">Two</span></div>
 <div class="ln h" style="font-size:236px"><span id="h2">clocks.</span></div>
 <div class="ln serif" style="font-size:158px;color:#FF5B2B;line-height:1.1"><span id="h3">One container.</span></div>
 <div class="ln lab" style="margin-top:44px"><span id="h4">Demurrage vs detention, in 20 seconds</span></div>
</div>

<!-- world (S2 + S3) -->
<div id="world" class="abs">
 <svg class="abs" style="left:0;top:0" width="3000" height="1920" viewBox="0 0 3000 1920">
  <g id="term" fill="none" stroke="#0D2B28" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
   <path id="tpath" d="M940 1130 V1190 H72 V840 H940 V920" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
   <path id="tpath2" d="M940 1060 V1130" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" opacity="0"/>
   <g id="fence" stroke-width="2" stroke="#B9CEC9">{"".join(f'<line x1="{100+i*34}" y1="852" x2="{100+i*34}" y2="880"/>' for i in range(25))}</g>
  </g>
  <g id="gate" stroke="#FF5B2B" stroke-width="5" stroke-linecap="round"><line x1="940" y1="920" x2="940" y2="1130" stroke-dasharray="3 12"/></g>
  <path id="road" d="M940 1175 H2060" stroke="#0D2B28" stroke-width="3" stroke-dasharray="3 14" fill="none" stroke-linecap="round" opacity="0"/>
  <g id="depot" fill="none" stroke="#0D2B28" stroke-width="3.5" opacity="0" stroke-linejoin="round"><path d="M1560 1010 H1740 V1190 H1560 Z"/></g>
  <path id="arrow" d="M1285 1095 H1530" stroke="#FF5B2B" stroke-width="5" fill="none" stroke-dasharray="14 12" stroke-linecap="round" opacity="0"/>
 </svg>
 <div id="tlab" class="abs lab" style="left:100px;top:896px;font-size:22px;opacity:.7">Terminal</div>
 <div id="glab" class="abs lab" style="left:858px;top:1200px;font-size:20px;color:#FF5B2B">Gate</div>
 <div id="dlab" class="abs lab" style="left:1566px;top:1206px;font-size:20px;opacity:.75">Empty return</div>
 <div id="cont" class="abs">{CONT}</div>

 <div id="s2" class="abs" style="left:72px;top:300px;width:880px">
  <div class="lab" id="s2l" style="color:#FF5B2B">Clock 01 · inside the gate</div>
  <div class="ln serif" style="font-size:178px;line-height:1;margin-top:116px"><span id="s2t">Demurrage</span></div>
 </div>
 <div id="s2b" class="abs" style="left:72px;top:1290px;width:830px">
  <div class="body" id="s2b1">Charged when a full container stays inside the terminal beyond its free time.</div>
  <div class="small" id="s2b2" style="margin-top:26px">Starts at discharge · stops at gate-out</div>
 </div>
 <div id="s3" class="abs" style="left:872px;top:300px;width:880px">
  <div class="lab" id="s3l" style="color:#FF5B2B">Clock 02 · outside the gate</div>
  <div class="ln serif" style="font-size:178px;line-height:1;margin-top:116px"><span id="s3t">Detention</span></div>
 </div>
 <div id="s3b" class="abs" style="left:872px;top:1290px;width:830px">
  <div class="body" id="s3b1">Charged when the container stays with you, outside the terminal, beyond free time.</div>
  <div class="small" id="s3b2" style="margin-top:26px">Starts at gate-out · stops when the empty is back</div>
 </div>
</div>

<!-- S4 free time -->
<div id="s4" class="abs" style="left:0;top:0;width:1080px;height:1920px;color:#EAF4F1;opacity:0">
 <div class="abs" style="left:72px;top:300px;width:880px">
  <div class="lab" id="s4l" style="color:#8FE3C6">The rule that sets both</div>
  <div class="ln serif" style="font-size:170px;line-height:1.02;margin-top:110px"><span id="s4t1">Free time</span></div>
  <div class="ln serif" style="font-size:170px;line-height:1.02;color:#8FE3C6"><span id="s4t2">comes first.</span></div>
 </div>
 <div class="abs" style="left:72px;top:930px;width:868px">
  <div id="bfree" class="abs bar" style="left:0;top:0;width:0;background:#8FE3C6"></div>
  <div id="bchg" class="abs bar" style="left:520px;top:0;width:0;background:#FF5B2B"></div>
  <div id="ticks"></div>
  <div id="ph" class="abs" style="left:0;top:-24px;width:6px;height:158px;background:#EAF4F1;border-radius:3px"></div>
  <div id="fl" class="abs lab" style="left:0;top:150px;color:#8FE3C6;font-size:24px;opacity:0">Free time</div>
  <div id="cl" class="abs lab" style="left:520px;top:150px;color:#FF5B2B;font-size:24px;opacity:0;white-space:nowrap">Charges per day</div>
 </div>
 <div class="abs h" id="dayn" style="left:72px;top:1130px;font-size:150px;opacity:0;white-space:nowrap">Day 1</div>
 <div class="abs body" id="s4b" style="left:72px;top:1330px;width:820px;font-size:44px">Both clocks start only after your free time runs out.</div>
 <div class="abs small" id="s4n" style="left:72px;top:1480px;width:820px;font-size:25px;opacity:.6">Illustrative · free days differ by port, carrier and contract</div>
</div>

<div id="blinds" class="abs" style="inset:0;pointer-events:none">{"".join(f'<div style="top:{i*160}px"></div>' for i in range(12))}</div>

<!-- end -->
<div id="end" class="abs">
 <div class="abs" style="left:72px;top:300px;width:880px">
  <div class="lab" id="e0" style="color:#0D2B28">Before you book</div>
  <div class="ln h" style="font-size:150px;margin-top:110px;color:#fff"><span id="e1">Read the</span></div>
  <div class="ln serif" style="font-size:176px;line-height:1.05;color:#0D2B28"><span id="e2">free time.</span></div>
 </div>
 <div class="abs body" id="e3" style="left:72px;top:900px;width:780px;font-size:48px">Ask your forwarder for free days, by port and carrier.</div>
 <div class="abs" id="e4" style="left:72px;top:1180px;display:flex;flex-direction:column;gap:36px">
  <div style="font-weight:800;font-size:70px;letter-spacing:-.03em">linkwinco.com</div>
  {signature()}
 </div>
</div>

<div id="dial" class="abs"><svg viewBox="-100 -100 200 200" width="200" height="200">
 <circle id="dring" r="96" fill="none" stroke="var(--dc)" stroke-width="2.6" stroke-dasharray="603.2" stroke-dashoffset="603.2" transform="rotate(-90)"/>
 <g id="dticks">{TICKS}</g>
 <circle id="darc" r="70" fill="none" stroke="#FF5B2B" stroke-width="16" stroke-dasharray="439.8" stroke-dashoffset="439.8" transform="rotate(-90)" opacity=".9"/>
 <g id="dhand"><line x1="0" y1="14" x2="0" y2="-78" stroke="#FF5B2B" stroke-width="5" stroke-linecap="round"/></g>
 <circle r="7" fill="var(--dc)"/><circle r="3" fill="#FF5B2B"/></svg></div>

<div id="meter" class="abs" style="left:72px;top:1560px;width:936px;height:6px">{"".join(f'<div style="left:{i*29.5}px"></div>' for i in range(32))}</div>

<script>
const T={BEAT},DUR={DUR};
const B=k=>k*T;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const seg=(t,a,b)=>cl((t-a)/(b-a));
const E={{
 oExp:x=>x>=1?1:1-Math.pow(2,-10*x), oCub:x=>1-Math.pow(1-x,3), ioCub:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
 oBack:x=>{{const c=1.70158,d=c+1;return 1+d*Math.pow(x-1,3)+c*Math.pow(x-1,2)}}, iCub:x=>x*x*x,
 spr:x=>x<=0?0:x>=1?1:1-Math.exp(-7*x)*Math.cos(13*x), lin:x=>x}};
const $=id=>document.getElementById(id);
const lerp=(a,b,p)=>a+(b-a)*p;
function mixc(a,b,p){{const f=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));const A=f(a),Bc=f(b);return 'rgb('+A.map((v,i)=>Math.round(lerp(v,Bc[i],p))).join(',')+')'}}
function up(el,p,dist=118){{el.style.transform=`translateY(${{(1-p)*dist}}%)`}}
function fade(el,p){{el.style.opacity=p}}
function mk(){{const m=$('meter').children;for(let i=0;i<32;i++){{}}}}
// ticks of timeline
(function(){{const w=$('ticks');for(let i=0;i<=10;i++){{const d=document.createElement('div');d.className='abs';d.style.cssText=`left:${{i*86.8-1}}px;top:124px;width:2px;height:${{i==6?0:14}}px;background:#EAF4F1;opacity:.5`;w.appendChild(d)}}}})();
function render(t){{
 const b4=B(3.5),b11=B(10.5),b18=B(17.5),b25=B(24.5);
 // ---- dial: state machine
 const dial=$('dial'); let cx,cy,sz,dc,arc=0,ringP=seg(t,0.05,.75);
 const hookC=[540,830,980], s2C=[895,320,180];
 if(t<b4){{cx=hookC[0];cy=hookC[1];sz=hookC[2];dc=mixc('#B9CEC9','#B9CEC9',0)}}
 else{{const p=E.oExp(seg(t,b4,b4+.7));cx=lerp(hookC[0],s2C[0],p);cy=lerp(hookC[1],s2C[1],p);sz=lerp(hookC[2],s2C[2],p);dc=mixc('#B9CEC9','#0D2B28',seg(t,b4,b4+.5))}}
 if(t>=b18){{ // dark scene: dial lights up pale
   const p=seg(t,b18,b18+.4);dc=mixc('#0D2B28','#EAF4F1',p)}}
 if(t>=b25) dc=mixc('#EAF4F1','#0D2B28',seg(t,b25,b25+.3));
 dial.style.transform=`translate(${{cx-sz/2}}px,${{cy-sz/2}}px) scale(${{sz/200}})`; dial.style.setProperty('--dc',dc); dial.style.zIndex=(t<b4)?1:10;
 $('dring').style.strokeDashoffset=603.2*(1-E.oCub(ringP));
 // hand: 30deg per beat, spring tick
 const k=Math.floor(t/T), f=(t/T-k)*T; const ang=30*(k+E.spr(cl(f/.28)))*1;
 $('dhand').setAttribute('transform','rotate('+ang+')');
 // arc (elapsed) S2 and S3 fill; hidden otherwise
 let ap=0; if(t>=b4&&t<b11) ap=E.ioCub(seg(t,b4+.4,b11-.3)); else if(t>=b11&&t<b18) ap=E.ioCub(seg(t,b11+.5,b18-.3)); else if(t>=b18) ap=0;
 let ao=(t<b4)?0:(t>=b18?0:1); $('darc').style.strokeDashoffset=439.8*(1-ap); $('darc').style.opacity=ao*.9;
 // ---- bg + brand
 $('brand').style.opacity=(t<b18? (.75*seg(t,.4,.9)):0);
 // ---- hook
 const hp=(a,d)=>E.oExp(seg(t,a,a+d));
 up($('h1'),hp(.12,.7)); up($('h2'),hp(.26,.7)); up($('h3'),hp(.55,.75)); up($('h4'),hp(1.0,.6));
 const hout=E.iCub(seg(t,b4-.05,b4+.45));
 $('hook').style.transform=`translateY(${{-hout*260}}px)`; $('hook').style.opacity=1-seg(t,b4,b4+.45);
 // ---- world pan + container
 const panStart=b11-.12, pan=E.ioCub(seg(t,panStart,panStart+.75)); const camx=800*pan;
 $('world').style.transform=`translateX(${{-camx}}px)`;
 $('world').style.visibility=(t>=b4-.1&&t<b18+.3)?'visible':'hidden';
 // terminal draw
 const td=E.ioCub(seg(t,b4+.15,b4+1.0)); $('tpath').style.strokeDashoffset=1-td; $('fence').style.opacity=seg(t,b4+.7,b4+1.1)*.9;
 $('tlab').style.opacity=seg(t,b4+.8,b4+1.1)*.7; $('glab').style.opacity=seg(t,b4+.9,b4+1.2);
 $('gate').style.opacity=seg(t,b4+.8,b4+1.2);
 // container: drop in S2, then leave through gate
 const drop=E.spr(seg(t,b4+.55,b4+1.3)), cy0=1010;
 let cxw=150+72, cyw=cy0 - (1-drop)*420, rot=0;
 const jig = (t>B(8)&&t<B(8)+.3)? Math.sin((t-B(8))*60)*3*(1-seg(t,B(8),B(8)+.3)):0;
 const exit=E.ioCub(seg(t,panStart-.05,panStart+.85)); // moves 222 -> 1135
 cxw=lerp(222,1135,exit)+jig; cyw=cyw + 0;
 if(t>=b11){{cyw=cy0+ Math.sin(seg(t,b11,b11+1)*Math.PI)*0}}
 $('cont').style.transform=`translate(${{cxw}}px,${{cyw}}px) rotate(${{rot}}deg)`;
 $('cont').style.opacity=seg(t,b4+.5,b4+.7);
 // S2 text
 up($('s2t'),E.oExp(seg(t,b4+.1,b4+.8))); $('s2l').style.opacity=seg(t,b4+.1,b4+.4);
 $('s2b').style.opacity=seg(t,b4+1.3,b4+1.7); $('s2b').style.transform=`translateY(${{(1-E.oExp(seg(t,b4+1.3,b4+1.9)))*40}}px)`;
 // S3 text + route
 up($('s3t'),E.oExp(seg(t,b11+.15,b11+.85))); $('s3l').style.opacity=seg(t,b11+.15,b11+.45);
 const s3in=seg(t,b11+1.0,b11+1.5); $('s3b').style.opacity=s3in; $('s3b').style.transform=`translateY(${{(1-E.oExp(seg(t,b11+1.0,b11+1.6)))*40}}px)`;
 $('road').style.opacity=seg(t,b11+.5,b11+.9); $('depot').style.opacity=seg(t,b11+.9,b11+1.3); $('dlab').style.opacity=seg(t,b11+1.1,b11+1.4)*.75;
 $('arrow').style.opacity=seg(t,b11+1.2,b11+1.5); $('arrow').style.strokeDashoffset=-(t*60)%26;
 // S2 body is on world -> naturally pans out. fade S2 text as it leaves handled by pan.
 // ---- blinds + dark S4
 const bl=[...$('blinds').children]; const bt=b18-.3; // cover 0.3 -> reveal 0.3
 bl.forEach((d,i)=>{{const o=i*.018; let h; if(t<b18) h=E.ioCub(seg(t,bt+o,b18+o-.02)); else h=1-E.ioCub(seg(t,b18+.04+o,b18+.4+o)); d.style.height=(h*161)+'px'; d.style.top=(t<b18? i*160 : i*160+ (1-h)*0)+'px'}});
 $('dark').style.opacity=(t>=b18-.02&&t<b25+.85)?1:0;
 $('s4').style.opacity=(t>=b18&&t<b25+.85)?1:0;
 // S4 content
 up($('s4t1'),E.oExp(seg(t,b18+.25,b18+.9))); up($('s4t2'),E.oExp(seg(t,b18+.4,b18+1.05))); $('s4l').style.opacity=seg(t,b18+.2,b18+.5);
 const fillF=E.ioCub(seg(t,b18+1.0,b18+2.3)), fillC=E.ioCub(seg(t,b18+2.4,b18+3.6));
 $('bfree').style.width=(520*fillF)+'px'; $('bchg').style.width=(348*fillC)+'px';
 // stepped playhead (half-beat steps)
 const steps=Math.floor(seg(t,b18+1.0,b18+3.6)*10+1e-6); const ps=(t>=b18+1.0)?steps:0; const frac=(t-(b18+1.0))/(2.6)*10-steps;
 let phx=ps*86.8 + (ps<10?E.spr(cl(frac*3.2))*0:0);
 const dn=Math.min(10,ps+1);$('dayn').innerHTML=(dn<=6?'Day '+dn+' <span class="serif" style="font-size:90px;color:#8FE3C6">free</span>':'Day '+dn+' <span class="serif" style="font-size:90px;color:#FF5B2B">charging</span>');$('dayn').style.opacity=seg(t,b18+1.0,b18+1.2);
 $('ph').style.transform=`translateX(${{Math.min(phx,862)}}px)`; $('ph').style.opacity=seg(t,b18+.95,b18+1.1);
 $('fl').style.opacity=seg(t,b18+1.3,b18+1.7); $('cl').style.opacity=seg(t,b18+2.5,b18+2.9);
 $('s4b').style.opacity=seg(t,b18+1.6,b18+2.0); $('s4b').style.transform=`translateY(${{(1-E.oExp(seg(t,b18+1.6,b18+2.3)))*40}}px)`;
 $('s4n').style.opacity=seg(t,b18+2.3,b18+2.8)*.6;
 // ---- end iris from dial centre
 const ir=E.ioCub(seg(t,b25-.05,b25+.75)); $('end').style.clipPath=`circle(${{ir*2300}}px at 895px 320px)`;
 up($('e1'),E.oExp(seg(t,b25+.45,b25+1.1))); up($('e2'),E.oExp(seg(t,b25+.6,b25+1.3))); $('e0').style.opacity=seg(t,b25+.4,b25+.7);
 $('e3').style.opacity=seg(t,b25+1.3,b25+1.7); $('e3').style.transform=`translateY(${{(1-E.oExp(seg(t,b25+1.3,b25+2.0)))*40}}px)`;
 $('e4').style.opacity=seg(t,b25+1.9,b25+2.3); $('e4').style.transform=`translateY(${{(1-E.oExp(seg(t,b25+1.9,b25+2.6)))*40}}px)`;
 // ---- meter ticks
 const mt=$('meter').children; for(let i=0;i<32;i++){{const on=t>=B(i);const c=t>=b25? '#0D2B28' : (t>=b18?'#8FE3C6':'#0D2B28');mt[i].style.background=on?c:(t>=b18&&t<b25?'#2A4A46':(t>=b25?'rgba(13,43,40,.25)':'#B9CEC9'));mt[i].style.opacity=on?1:.9;if(on&&t-B(i)<.2)mt[i].style.transform='scaleY('+(1+ (1-(t-B(i))/.2)*1.8)+')';else mt[i].style.transform='none'}}
 $('meter').style.opacity=seg(t,.1,.4);
}}
</script></body></html>'''.replace("__MARK__", MARK_CSS)

def main():
    from playwright.sync_api import sync_playwright
    preview = None
    if "--preview" in sys.argv: preview = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
    os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    tpl = os.path.join(ROOT, "templates", SLUG + ".html")
    open(tpl, "w", encoding="utf-8").write(html())
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--font-render-hinting=none", "--force-color-profile=srgb"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        msgs = []; pg.on("pageerror", lambda e: msgs.append(str(e))); pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        pg.goto("file://" + tpl, wait_until="networkidle"); pg.evaluate("document.fonts.ready.then(()=>true)"); pg.wait_for_timeout(500)
        if preview:
            os.makedirs(os.path.join(WORK, "preview"), exist_ok=True)
            for t in preview:
                pg.evaluate(f"render({t})"); pg.screenshot(path=os.path.join(WORK, "preview", f"t{t:05.2f}.png"))
            print(msgs); b.close(); return
        silent = os.path.join(WORK, "video.mp4")
        ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", "60", "-c:v", "png", "-i", "-",
            "-vf", "tmix=frames=2,select='not(mod(n,2))',setpts=N/30/TB,scale=in_range=pc:out_range=tv,format=yuv420p", "-r", "30",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-level", "4.1", silent], stdin=subprocess.PIPE)
        n = int(round(DUR * 60)); t0 = time.time()
        for f in range(n):
            pg.evaluate(f"render({f/60})"); shot = pg.screenshot(type="png"); ff.stdin.write(shot)
            if f == 70: open(os.path.join(WORK, "cover.png"), "wb").write(shot)
            if f % 120 == 0: print(f"frame {f}/{n} {time.time()-t0:.0f}s", flush=True)
        ff.stdin.close(); ff.wait(); b.close(); print(msgs)

if __name__ == "__main__":
    main()
