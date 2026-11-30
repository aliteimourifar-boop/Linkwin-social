#!/usr/bin/env python3
"""2026-11-30 Reel — "That FTA tariff isn't automatic": certificate of origin (EN, ~24 s).

Art direction "Fibre Proof": a watermark-folio / notarial-paper piece. Macro paper fibre (real generated
grain, not a photo of a document), Prussian-ink typography, gold-leaf rules and a single sealing-wax stamp.
No official form is imitated. Type: Fraunces 700/600 italic + IBM Plex Mono. Motion: focus-pull (blur→sharp)
line reveals, a spring-dropped wax seal, typewriter field fills, an ink-wipe into the twist, a rising
end-card sheet. Cuts land on bars of Scott Buckley "With These Hands" (piano, strings and synth;
contemplative neo-classical, felt ~80.75 BPM). Palette: paper #EFE8D8, ink #1A3048, gold #C4A46A, wax #7A2E2A.
Safe zones: text y 240–1580, x 72–940. Real licensed music only; no synthesized bed.

Facts (evergreen, checked 30 Nov 2026 against China FTA Network practice and MOFCOM 16 Nov 2026 on FTA 3.0):
a certificate of origin states the country of origin of the goods and is the document used to claim an
FTA preferential tariff; it must be consistent with the commercial invoice, the HS classification and
the origin rule of the agreement being claimed; MOFCOM is clear that FTA 3.0 does not itself add new
tariff preferences — existing ACFTA/RCEP rates still need a valid certificate (or origin declaration).
Tip: apply before the goods ship. No people, flags, maps, leaders or politics.
"""
import os, sys, json, subprocess, time
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature

OUT = os.path.join(ROOT, "posts", "2026-11-30", "reel")
WORK = "/tmp/reel30"
G = json.load(open(os.path.join(ROOT, "posts/2026-11-30/audio/grid.json")))
BARS = G["bars_rel"]
DUR = G["DUR"]
SLUG = "2026-11-30-reel-certificate-of-origin-en"
AUDIO = os.path.join(ROOT, "posts/2026-11-30/audio/with-these-hands-seg.wav")
GRAIN = "../posts/2026-11-30/paper-grain.jpg"


def html():
    b = ",".join(f"{x:.4f}" for x in BARS)
    return r'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<style>
@font-face{font-family:Fraunces;src:url('../fonts/lib/fraunces-latin-600-normal.woff2') format('woff2');font-weight:600;font-style:normal;font-display:block}
@font-face{font-family:Fraunces;src:url('../fonts/lib/fraunces-latin-700-normal.woff2') format('woff2');font-weight:700;font-style:normal;font-display:block}
@font-face{font-family:Fraunces;src:url('../fonts/lib/fraunces-latin-600-italic.woff2') format('woff2');font-weight:600;font-style:italic;font-display:block}
@font-face{font-family:'IBM Plex Mono';src:url('../fonts/lib/ibm-plex-mono-latin-400-normal.woff2') format('woff2');font-weight:400;font-style:normal;font-display:block}
@font-face{font-family:'IBM Plex Mono';src:url('../fonts/lib/ibm-plex-mono-latin-500-normal.woff2') format('woff2');font-weight:500;font-style:normal;font-display:block}
@font-face{font-family:'IBM Plex Mono';src:url('../fonts/lib/ibm-plex-mono-latin-600-normal.woff2') format('woff2');font-weight:600;font-style:normal;font-display:block}
:root{--paper:#EFE8D8;--ink:#1A3048;--gold:#C4A46A;--wax:#7A2E2A;--rule:rgba(26,48,72,.18)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--paper);color:var(--ink);
  font-family:Fraunces,serif;-webkit-font-smoothing:antialiased}
.abs{position:absolute}
#grain{inset:-80px;background:url('GRAIN') center/cover no-repeat;opacity:.55;will-change:transform}
#veil{inset:0;background:radial-gradient(ellipse at 50% 40%, rgba(239,232,216,.15), rgba(239,232,216,0) 55%)}
.kicker{font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:22px;letter-spacing:.22em;text-transform:uppercase;opacity:.7}
.h{font-weight:700;letter-spacing:-.03em;line-height:.94}
.it{font-weight:600;font-style:italic;letter-spacing:-.02em}
.mono{font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:.02em}
.ln{overflow:hidden;padding:0 0 .12em;margin-bottom:-.12em}
.ln>span{display:block;will-change:transform,filter,opacity}
#hook{left:72px;top:520px;width:920px;z-index:4}
#folio{left:64px;top:300px;width:952px;height:1280px;background:rgba(251,246,236,.92);
  box-shadow:0 24px 80px rgba(26,48,72,.12);padding:72px 64px 56px;z-index:5;
  border:1px solid rgba(196,164,106,.45)}
#folio .tick{position:absolute;width:22px;height:22px;border-color:var(--gold);border-style:solid}
#folio .tl{top:18px;left:18px;border-width:2px 0 0 2px}
#folio .tr{top:18px;right:18px;border-width:2px 2px 0 0}
#folio .bl{bottom:18px;left:18px;border-width:0 0 2px 2px}
#folio .br{bottom:18px;right:18px;border-width:0 2px 2px 0}
#seal{width:210px;height:210px;right:70px;top:86px;z-index:6;transform-origin:50% 50%}
#fields{margin-top:48px}
.field{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:22px 0;
  border-bottom:1px solid var(--rule);font-size:28px;overflow:hidden}
.field .k{opacity:.7;text-transform:uppercase;letter-spacing:.14em;font-size:20px}
.field .v{color:var(--wax);font-weight:600}
#twist{left:72px;top:620px;width:900px;z-index:7}
#tip{left:72px;top:700px;width:900px;z-index:8}
#end{inset:0;z-index:9;display:flex;flex-direction:column;justify-content:center;padding:0 80px 80px;
  background:transparent}
#end .rule{width:180px;height:3px;background:var(--gold);margin:36px 0 44px}
.lw-sig{--lw-sig-h:88px;--lw-ink:#1A3048;--lw-seal:#C4A46A}
__MARK__
</style></head><body>
<div id="grain" class="abs"></div>
<div id="veil" class="abs"></div>
<div id="kicker" class="abs kicker" style="left:72px;top:250px">Trade notes · LinkWin</div>

<div id="hook" class="abs">
  <div class="ln h" style="font-size:118px"><span id="h1">That FTA tariff</span></div>
  <div class="ln it" style="font-size:108px;color:#7A2E2A;margin-top:16px"><span id="h2">isn't automatic.</span></div>
</div>

<div id="folio" class="abs">
  <i class="tick tl"></i><i class="tick tr"></i><i class="tick bl"></i><i class="tick br"></i>
  <div class="kicker" style="opacity:.65;font-size:20px" id="fk">Preferential tariffs</div>
  <div class="ln h" style="font-size:86px;margin-top:28px;max-width:620px"><span id="ft">Certificate of origin</span></div>
  <div class="ln" style="font-size:38px;line-height:1.32;margin-top:36px;max-width:720px;font-weight:600">
    <span id="fb">It states the country where the goods were made — the document you use to claim an FTA rate.</span>
  </div>
  <div id="fields">
    <div class="field mono" id="f1"><span class="k">Invoice</span><span class="v" id="f1v"></span></div>
    <div class="field mono" id="f2"><span class="k">HS code</span><span class="v" id="f2v"></span></div>
    <div class="field mono" id="f3"><span class="k">Origin rule</span><span class="v" id="f3v"></span></div>
  </div>
  <div id="seal" class="abs">
    <svg viewBox="0 0 210 210" width="210" height="210">
      <circle cx="105" cy="105" r="100" fill="none" stroke="#7A2E2A" stroke-width="7"/>
      <circle cx="105" cy="105" r="90" fill="none" stroke="#7A2E2A" stroke-width="1.5"/>
      <circle cx="105" cy="105" r="78" fill="none" stroke="#7A2E2A" stroke-width="1.5"/>
      <text x="105" y="100" text-anchor="middle" fill="#7A2E2A" font-family="Fraunces,serif" font-size="28" font-weight="700">ORIGIN</text>
      <line x1="58" y1="114" x2="152" y2="114" stroke="#7A2E2A" stroke-width="1.2"/>
      <text x="105" y="136" text-anchor="middle" fill="#7A2E2A" font-family="IBM Plex Mono,monospace" font-size="11" font-weight="500" letter-spacing="3">C / O</text>
    </svg>
  </div>
</div>

<div id="twist" class="abs">
  <div class="ln kicker" style="margin-bottom:18px"><span id="t0">A practical note</span></div>
  <div class="ln h" style="font-size:92px"><span id="t1">FTA 3.0 does not</span></div>
  <div class="ln h" style="font-size:92px"><span id="t2">replace this.</span></div>
  <div class="ln" style="font-size:36px;line-height:1.35;margin-top:32px;font-weight:600;max-width:860px">
    <span id="t3">The upgrade adds rules and facilitation, not a new round of tariff cuts. Existing preferences still need a valid certificate.</span>
  </div>
</div>

<div id="tip" class="abs">
  <div class="ln kicker" style="margin-bottom:18px"><span id="p0">Before you ship</span></div>
  <div class="ln h" style="font-size:96px"><span id="p1">Apply for it</span></div>
  <div class="ln it" style="font-size:96px;color:#7A2E2A"><span id="p2">before the goods leave.</span></div>
</div>

<div id="end" class="abs">
  <div class="kicker" id="e0" style="opacity:0">Trade notes · LinkWin</div>
  <div class="h" id="e1" style="font-size:92px;margin-top:28px;max-width:860px;opacity:0">A valid certificate of origin, every time.</div>
  <div class="rule" id="e2" style="opacity:0;transform:scaleX(0);transform-origin:left center"></div>
  <div id="e3" style="opacity:0">__SIG__</div>
  <div class="mono" id="e4" style="margin-top:28px;font-size:36px;letter-spacing:.04em;opacity:0">linkwinco.com</div>
</div>

<script>
const B=[__BARS__];
const DUR=__DUR__;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>clamp((t-a)/Math.max(0.0001,b-a),0,1);
const cub=t=>t<0.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const oExp=t=>t===1?1:1-Math.pow(2,-10*t);
const oCub=t=>1-Math.pow(1-t,3);
const spring=(t)=>{const z=Math.exp(-7*t)*Math.cos(14*t);return 1-z;};
function up(el,p,y=80){if(!el)return;el.style.transform=`translateY(${(1-p)*y}px)`;el.style.filter=`blur(${(1-p)*8}px)`;el.style.opacity=p;}
function typewrite(el,s,p){const n=Math.floor(p*s.length);el.textContent=s.slice(0,n);}
function render(t){
  const g=document.getElementById('grain');
  const ks=1.07-0.07*oCub(seg(t,0,DUR));
  g.style.transform=`scale(${ks}) translate(${(t/DUR)*-16}px, ${(t/DUR)*-10}px)`;

  document.getElementById('hook').style.opacity=1-seg(t,B[1]-0.28,B[1]-0.02);
  up(document.getElementById('h1'), oExp(seg(t,0.08,0.70)), 90);
  up(document.getElementById('h2'), oExp(seg(t,0.32,1.05)), 90);
  document.getElementById('kicker').style.opacity=0.7*(1-seg(t,B[6]-0.2,B[7]));

  // folio from bar 1 to bar 5
  const fIn=spring(seg(t,B[1]-0.02,B[1]+0.85));
  const fOut=1-oCub(seg(t,B[5]-0.15,B[5]+0.4));
  const folio=document.getElementById('folio');
  folio.style.opacity=fIn*fOut;
  folio.style.transform=`translateY(${(1-fIn)*140}px) rotate(${(1-fIn)*-1.2}deg)`;
  up(document.getElementById('ft'), oExp(seg(t,B[1]+0.15,B[1]+0.85)));
  up(document.getElementById('fb'), oExp(seg(t,B[1]+0.35,B[1]+1.15)));
  document.getElementById('fk').style.opacity=0.65*fIn;

  const sl=document.getElementById('seal');
  const sp=spring(seg(t,B[1]+0.55,B[1]+1.25));
  sl.style.transform=`scale(${0.2+0.8*sp}) rotate(${(1-sp)*-18}deg)`;
  sl.style.opacity=sp*fOut;

  typewrite(document.getElementById('f1v'), 'must match', oExp(seg(t,B[3]+0.05,B[3]+0.7)));
  typewrite(document.getElementById('f2v'), 'must match', oExp(seg(t,B[3]+0.45,B[3]+1.15)));
  typewrite(document.getElementById('f3v'), 'must match', oExp(seg(t,B[3]+0.90,B[3]+1.60)));
  ['f1','f2','f3'].forEach((id,i)=>{
    const el=document.getElementById(id);
    const p=oCub(seg(t,B[3]+i*0.35,B[3]+0.35+i*0.35));
    el.style.opacity=p*fOut; el.style.transform=`translateX(${(1-p)*24}px)`;
  });

  // twist bar 5–6
  const tw=document.getElementById('twist');
  const twIn=oCub(seg(t,B[5],B[5]+0.55));
  const twOut=1-oCub(seg(t,B[6]-0.12,B[6]+0.28));
  tw.style.opacity=twIn*twOut;
  tw.style.clipPath=`inset(0 ${(1-twIn)*100}% 0 0)`;
  up(document.getElementById('t0'), oExp(seg(t,B[5]+0.05,B[5]+0.5)), 40);
  up(document.getElementById('t1'), oExp(seg(t,B[5]+0.12,B[5]+0.7)), 70);
  up(document.getElementById('t2'), oExp(seg(t,B[5]+0.25,B[5]+0.85)), 70);
  up(document.getElementById('t3'), oExp(seg(t,B[5]+0.45,B[5]+1.15)), 50);

  // tip bar 6–7
  const tip=document.getElementById('tip');
  const pIn=oCub(seg(t,B[6],B[6]+0.5));
  const pOut=1-oCub(seg(t,B[7]-0.12,B[7]+0.28));
  tip.style.opacity=pIn*pOut;
  up(document.getElementById('p0'), oExp(seg(t,B[6]+0.05,B[6]+0.45)), 40);
  up(document.getElementById('p1'), oExp(seg(t,B[6]+0.12,B[6]+0.7)), 80);
  up(document.getElementById('p2'), oExp(seg(t,B[6]+0.28,B[6]+0.9)), 80);

  // end card bar 7
  const end=document.getElementById('end');
  const eIn=oCub(seg(t,B[7],B[7]+0.7));
  end.style.opacity=eIn;
  end.style.transform=`translateY(${(1-eIn)*80}px)`;
  document.getElementById('e0').style.opacity=0.7*oExp(seg(t,B[7]+0.15,B[7]+0.55));
  const e1=document.getElementById('e1'); e1.style.opacity=oExp(seg(t,B[7]+0.25,B[7]+0.9));
  e1.style.transform=`translateY(${(1-oExp(seg(t,B[7]+0.25,B[7]+0.9)))*40}px)`;
  const e2=document.getElementById('e2'); const rp=oCub(seg(t,B[7]+0.5,B[7]+1.1));
  e2.style.opacity=rp; e2.style.transform=`scaleX(${rp})`;
  document.getElementById('e3').style.opacity=oExp(seg(t,B[7]+0.7,B[7]+1.25));
  document.getElementById('e4').style.opacity=oExp(seg(t,B[7]+0.9,B[7]+1.4));
}
</script></body></html>'''.replace("__MARK__", MARK_CSS).replace("__SIG__", signature()).replace("GRAIN", GRAIN).replace("__BARS__", b).replace("__DUR__", f"{DUR:.4f}")


def mux(video, audio, out, dur):
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error", "-i", video, "-i", audio,
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart", "-t", f"{dur:.3f}", out,
    ])


def story_encode(src, dest, dur):
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error", "-i", src,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M",
        "-g", "30", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-movflags", "+faststart", "-t", f"{dur:.3f}", dest,
    ])


def main():
    from playwright.sync_api import sync_playwright
    preview = None
    if "--preview" in sys.argv:
        preview = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
    os.makedirs(WORK, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    tpl = os.path.join(ROOT, "templates", SLUG + ".html")
    open(tpl, "w", encoding="utf-8").write(html())
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
                              args=["--font-render-hinting=none", "--force-color-profile=srgb"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        msgs = []
        pg.on("pageerror", lambda e: msgs.append(str(e)))
        pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        pg.goto("file://" + tpl, wait_until="networkidle")
        pg.evaluate("document.fonts.ready.then(()=>true)")
        pg.wait_for_timeout(600)
        if preview:
            prev = os.path.join(WORK, "preview")
            os.makedirs(prev, exist_ok=True)
            for t in preview:
                pg.evaluate(f"render({t})")
                pg.screenshot(path=os.path.join(prev, f"t{t:05.2f}.png"))
            print("preview msgs", msgs)
            b.close()
            return
        silent = os.path.join(WORK, "video.mp4")
        ff = subprocess.Popen([
            "ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", "60", "-c:v", "png", "-i", "-",
            "-vf", "tmix=frames=2,select='not(mod(n,2))',setpts=N/30/TB,scale=in_range=pc:out_range=tv,format=yuv420p",
            "-r", "30", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-level", "4.1", silent,
        ], stdin=subprocess.PIPE)
        n = int(round(DUR * 60))
        t0 = time.time()
        cover_at = 70  # fallback
        # cover around mid-folio (bar 2)
        cover_f = int(round(BARS[2] * 60))
        for f in range(n):
            pg.evaluate(f"render({f/60})")
            shot = pg.screenshot(type="png")
            ff.stdin.write(shot)
            if f == cover_f:
                open(os.path.join(WORK, "cover.png"), "wb").write(shot)
            if f % 120 == 0:
                print(f"frame {f}/{n} {time.time()-t0:.0f}s", flush=True)
        ff.stdin.close()
        rc = ff.wait()
        b.close()
        print("ffmpeg", rc, "msgs", msgs)
        if rc != 0:
            sys.exit(rc)

    reel = os.path.join(OUT, "2026-11-30-certificate-of-origin-en.mp4")
    story = os.path.join(OUT, "2026-11-30-certificate-of-origin-en-story.mp4")
    cover = os.path.join(OUT, "2026-11-30-certificate-of-origin-en-cover.jpg")
    mux(silent, AUDIO, reel, DUR)
    story_encode(reel, story, DUR)
    Image.open(os.path.join(WORK, "cover.png")).convert("RGB").save(cover, "JPEG", quality=92, subsampling=0, optimize=True)
    for pth in (reel, story, cover):
        print(pth, os.path.getsize(pth), "bytes")


if __name__ == "__main__":
    main()
