import sys, io
sys.path.insert(0, "/workspace/Linkwin-social/tools")
import render as R
from playwright.sync_api import sync_playwright
from PIL import Image
src = "/workspace/Linkwin-social/posts/2026-12-27/wechat/wechat-moments-en.html"
out = "/workspace/Linkwin-social/posts/2026-12-27/wechat/wechat-moments-en.png"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=R.CHROME, args=["--font-render-hinting=none", "--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": 1080, "height": 1440}, device_scale_factor=1)
    pg.goto("file://" + src, wait_until="networkidle")
    pg.evaluate("document.fonts.ready.then(() => true)")
    pg.wait_for_timeout(500)
    res = pg.evaluate(R.CHECK_JS)
    # layout report
    info = pg.evaluate("""() => { const q=s=>{const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)];};
      return {head:q('.head'), table:q('table'), rules:q('.rules'), checks:q('.checks'), foot:q('.foot'), sig:q('.lw-sig'), fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)}; }""")
    png = pg.screenshot(type="png")
    b.close()
Image.open(io.BytesIO(png)).convert("RGB").save(out, "PNG", optimize=True)
print(res); print(info)
