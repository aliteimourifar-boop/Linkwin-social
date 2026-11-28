#!/usr/bin/env python3
"""v2 (29 Nov 2026) for Ali's 1 Dec ship Reel.
Renders ONLY crisp, full-frame transparent PNG layers with headless Chrome (HarfBuzz shaping, real kerning):
  logo, l1, l2 (beat 1), b1, b2 (beat 2), url.   Animation + compositing happen in one ffmpeg pass
(see build_2026-12-01_ali_reel_v2.sh): footage is scaled once (lanczos) and encoded once, no grade/grain/vignette.
usage: render_2026-12-01_ali_reel_v2.py <outdir>
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from playwright.sync_api import sync_playwright
from linkwin_mark import MARK_CSS, signature

CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/v2/layers"
os.makedirs(OUT, exist_ok=True)
FONT = "/usr/share/fonts/truetype/sand-box/google/Inter Tight/InterTight-VariableFont_wght.ttf"

# Layout grid (1080x1920): left margin 88 px for BOTH text and logo; text starts below the 220 px Reels top zone;
# right margin >= 150 px (button column); logo bottom edge < 1600 px (bottom 320 px zone).
M = 88
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'IT';src:url('file://{FONT}');font-weight:100 900;font-style:normal}}
{MARK_CSS}
html,body{{margin:0;background:transparent}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'IT','Inter Tight',sans-serif;
  color:#F6F3EC;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;
  font-kerning:normal;font-feature-settings:'kern' 1,'liga' 1,'calt' 1,'ss03' 0;font-optical-sizing:auto}}
.t{{position:absolute;left:{M}px;margin:0;white-space:nowrap;font-weight:500;font-size:68px;line-height:1;letter-spacing:-0.012em;
  text-shadow:0 1px 2px rgba(10,14,18,.28),0 6px 28px rgba(10,14,18,.32)}}
.t.brand{{font-weight:600}}
#l1{{top:262px}} #l2{{top:{262+84}px}}
#b1{{top:262px}} #b2{{top:{262+84}px}}
#url{{top:262px;font-size:40px;font-weight:450;letter-spacing:0.045em;text-shadow:0 1px 2px rgba(10,14,18,.3),0 4px 20px rgba(10,14,18,.32)}}
#logo{{position:absolute;left:{M}px;top:1478px;--lw-sig-h:50px;--lw-seal:#F6F3EC;--lw-ink:#F6F3EC;
  filter:drop-shadow(0 1px 6px rgba(10,14,18,.35))}}
</style></head><body>
<p class="t" id="l1"><span class="brand">LinkWin</span> ships your cargo</p>
<p class="t" id="l2">from anywhere in China</p>
<p class="t" id="b1">To any destination</p>
<p class="t" id="b2">worldwide.</p>
<p class="t" id="url">linkwinco.com</p>
<div id="logo">{signature()}</div>
</body></html>"""
open(os.path.join(OUT, "layers.html"), "w").write(HTML)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto("file://" + os.path.join(OUT, "layers.html"))
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(600)
    ok = pg.evaluate("document.fonts.check(\"500 68px 'IT'\")")
    print("font loaded:", ok)
    ids = ["l1", "l2", "b1", "b2", "url", "logo"]
    boxes = {}
    for i in ids:
        boxes[i] = pg.evaluate(f"(()=>{{const r=document.getElementById('{i}').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}})()")
    print({k: [round(x) for x in v] for k, v in boxes.items()})
    for keep in ids:
        pg.evaluate("ids=>{for(const i of ids){document.getElementById(i).style.visibility=(i===window.__keep)?'visible':'hidden'}}", ids) if False else None
        pg.evaluate(f"(()=>{{window.__keep='{keep}';for(const i of {ids}){{document.getElementById(i).style.visibility=(i==='{keep}')?'visible':'hidden'}}}})()")
        pg.screenshot(path=os.path.join(OUT, f"{keep}.png"), omit_background=True, full_page=False)
    b.close()
print("layers written to", OUT)
