#!/usr/bin/env python3
"""2027-01-01 — Reel Overlay Generator & Final Reel Assembler (FA & EN).
Art direction: Royal Indigo & Burnished Copper (strictly centered x=162..918, center=540).
Run with --overlays-only in Phase 1, or full mode in Phase 2 once reels/vo-fa.wav & vo-en.wav exist.
"""
import os, sys, subprocess
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature

BASE = os.path.join(ROOT, "posts/2027-01-01")
FONT_FA = os.path.join(ROOT, "posts/2026-12-31/assets")
REELS = os.path.join(BASE, "reels")
RAW = os.path.join(REELS, "raw")
OV = os.path.join(REELS, "overlays")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

CLIPS = [
    os.path.join(RAW, "clip1-30979.mp4"),
    os.path.join(RAW, "clip2-23550.mp4"),
    os.path.join(RAW, "clip3-35869.mp4"),
    os.path.join(RAW, "clip4-22961.mp4"),
]
MUSIC = os.path.join(RAW, "music.mp3")

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

def probe_dur(path):
    out = subprocess.check_output(
        f'ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "{path}"',
        shell=True, text=True
    ).strip()
    return float(out)

def font_css():
    css = ""
    for wt, name in [(400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold")]:
        css += f"@font-face{{font-family:'Vazirmatn';src:url('file://{FONT_FA}/Vazirmatn-{name}.ttf');font-weight:{wt};}}\n"
    css += f"""
    @font-face{{font-family:'Sora';src:url('file://{ROOT}/fonts/sora/Sora-VariableFont_wght.ttf');font-weight:100 900;}}
    @font-face{{font-family:'Figtree';src:url('file://{ROOT}/fonts/figtree/Figtree-Variable.ttf');font-weight:100 900;}}
    """
    return css

def render_overlay_png(page, html, out_png, transparent=True):
    page.set_viewport_size({"width": 1080, "height": 1920})
    page.set_content(html, wait_until="load")
    page.evaluate("document.fonts.ready")
    page.screenshot(path=out_png, omit_background=transparent)

def make_brand_overlay(page):
    sig = signature()
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {MARK_CSS}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative;}}
    .lw-wrap{{
      position:absolute; left:88px; top:1478px;
      --lw-sig-h: 50px; --lw-seal: #F6F3EC; --lw-ink: #F6F3EC;
      opacity: 0.66; filter: drop-shadow(0 2px 6px rgba(0,0,0,0.55));
    }}
    </style></head><body><div class="lw-wrap">{sig}</div></body></html>"""
    out = os.path.join(OV, "brand-mark.png")
    render_overlay_png(page, html, out, transparent=True)
    return out

def make_scene_overlay(page, lang, idx, tag, headline, body_html, sub_text, accent="#E07A3A"):
    fa = (lang == "fa")
    html = f"""<!doctype html><html lang="{lang}" dir="{'rtl' if fa else 'ltr'}"><head><meta charset="utf-8"><style>
    {font_css()}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{
      width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative;
      font-family:{'"Vazirmatn",sans-serif' if fa else '"Figtree",sans-serif'};
      direction:{'rtl' if fa else 'ltr'};
      -webkit-font-smoothing:antialiased;
    }}
    .display{{font-family:{'"Vazirmatn",sans-serif' if fa else '"Sora",sans-serif'};letter-spacing:{'0' if fa else '-0.02em'};}}
    /* STRICT HORIZONTAL CENTERING: x=162..918, width=756px, center=540px */
    .top-card{{
      position:absolute; left:162px; top:305px; width:756px;
      background:rgba(20,30,70,0.88);
      backdrop-filter:blur(12px);
      border:1.5px solid rgba(255,255,255,0.22);
      border-top:6px solid {accent};
      border-radius:20px; padding:28px 32px; color:#F8FAFC;
      box-shadow:0 18px 44px rgba(0,0,0,0.45);
    }}
    .tag{{
      display:inline-block; background:{accent}; color:#0D1533;
      font-size:18px; font-weight:800; padding:6px 16px; border-radius:8px; margin-bottom:14px;
    }}
    .h1{{font-size:{'35px' if fa else '33px'};font-weight:800;line-height:{'1.32' if fa else '1.18'};margin-bottom:14px;color:#FFFFFF;}}
    .sub-box{{
      position:absolute; left:162px; top:1190px; width:756px;
      background:rgba(13,21,51,0.92);
      border:1.5px solid rgba(224,122,58,0.55);
      border-radius:16px; padding:20px 26px; color:#FFFFFF;
      font-size:{'26px' if fa else '24px'}; font-weight:700;
      line-height:{'1.48' if fa else '1.36'}; text-align:center;
      box-shadow:0 12px 32px rgba(0,0,0,0.45);
    }}
    </style></head><body>
      <div class="top-card">
        <div class="tag">{tag}</div>
        <div class="display h1">{headline}</div>
        {body_html}
      </div>
      <div class="sub-box">{sub_text}</div>
    </body></html>"""
    out = os.path.join(OV, f"{lang}-scene-{idx}.png")
    render_overlay_png(page, html, out, transparent=True)
    return out

def make_end_card(page, lang):
    fa = (lang == "fa")
    sig = signature()
    tag = "قواعد رسمی اینکوترمز ۲۰۲۰ · ICC" if fa else "OFFICIAL ICC INCOTERMS® 2020"
    h1 = "پیش از امضای سفارش بعدی،<br>قیمت FOB را کنار CIF بگذارید." if fa else "Compare FOB vs. CIF Landed Cost<br>Before Signing Your Q1 Order."
    cta1 = "سیو کن برای سفارش بعدی · بفرست برای همکارت" if fa else "SAVE THIS CHECKLIST · SHARE WITH YOUR TEAM"
    cta2 = "منبع‌یابی مستقیم، بازرسی و حمل شفاف از گوانگژو" if fa else "Direct China Sourcing, QC & FOB Shipping from Guangzhou"
    html = f"""<!doctype html><html lang="{lang}" dir="{'rtl' if fa else 'ltr'}"><head><meta charset="utf-8"><style>
    {font_css()}{MARK_CSS}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{
      width:1080px;height:1920px;background:#0D1533;overflow:hidden;position:relative;
      font-family:{'"Vazirmatn",sans-serif' if fa else '"Figtree",sans-serif'};
      direction:{'rtl' if fa else 'ltr'}; color:#FFFFFF;
    }}
    .card{{
      position:absolute; left:162px; top:550px; width:756px;
      background:rgba(20,30,70,0.92);
      border:1.5px solid rgba(255,255,255,0.22);
      border-top:7px solid #E07A3A; border-radius:24px;
      padding:46px 40px; text-align:center;
      display:flex; flex-direction:column; align-items:center; gap:24px;
    }}
    .display{{font-family:{'"Vazirmatn",sans-serif' if fa else '"Sora",sans-serif'};}}
    .lw-end{{--lw-sig-h:52px;--lw-seal:#E07A3A;--lw-ink:#FFFFFF;}}
    </style></head><body>
      <div class="card">
        <div class="lw-end">{sig}</div>
        <div style="background:#1D4ED8;color:#FFFFFF;padding:8px 20px;border-radius:8px;font-size:18px;font-weight:800;">{tag}</div>
        <div class="display" style="font-size:{'38px' if fa else '36px'};font-weight:800;line-height:1.28;">{h1}</div>
        <div style="background:#E07A3A;color:#0D1533;padding:12px 24px;border-radius:12px;font-size:19px;font-weight:800;width:100%;">{cta1}</div>
        <div style="font-size:20px;color:#CBD5E1;font-weight:600;">{cta2}</div>
        <div style="font-size:32px;font-weight:800;color:#FDBA74;" dir="ltr">linkwinco.com</div>
      </div>
    </body></html>"""
    out = os.path.join(OV, f"{lang}-endcard.png")
    render_overlay_png(page, html, out, transparent=False)
    return out

SCENES_FA = [
    {"tag": "اینکوترمز ۲۰۲۰ · هشدار خرید", "headline": "چرا CIF ارزان‌تر اغلب گران‌تر تمام می‌شود؟",
     "body": "<div style='font-size:21px;color:#FDBA74;font-weight:700;'>EXW · FOB · CIF — مقایسهٔ ۳ قاعدهٔ اصلی خرید از چین</div>",
     "sub": "ارزان‌ترین پیش‌فاکتور CIF از چین، خیلی وقت‌ها در بندر مقصد گران‌ترین خرید شما می‌شود.", "accent": "#E07A3A"},
    {"tag": "قاعدهٔ EXW · درب کارخانه", "headline": "بارگیری و گمرک صادراتی با خریدار است",
     "body": "<div style='font-size:21px;color:#CBD5E1;font-weight:600;'>بدون نمایندهٔ محلی در چین، ریسک توقف بار بالاست.</div>",
     "sub": "در EXW، حتی بارگیری و گمرک صادراتی چین به عهدهٔ خریدار است.", "accent": "#93C5FD"},
    {"tag": "قاعدهٔ FOB · کنترل با خریدار", "headline": "فروشنده روی کشتی در بندر چین تحویل می‌دهد",
     "body": "<div style='font-size:21px;color:#BFDBFE;font-weight:700;'>انتخاب فورواردر + کرایه و هزینه‌های مقصد شفاف از روز اول</div>",
     "sub": "در FOB، کنترل فورواردر و هزینه‌های مقصد دست شماست.", "accent": "#3B82F6"},
    {"tag": "تلهٔ CIF · ریسک و هزینه‌های مقصد", "headline": "ریسک در بندر چین + بیمه فقط کلوز C",
     "body": "<div style='font-size:21px;color:#FDBA74;font-weight:700;'>کرایه‌های خیلی ارزان ← هزینه‌های سنگین DTHC و CISF در مقصد</div>",
     "sub": "در CIF ریسک در بندر چین منتقل می‌شود و کرایهٔ ارزان اغلب DTHC و CISF پنهان دارد.", "accent": "#E07A3A"},
]

SCENES_EN = [
    {"tag": "INCOTERMS® 2020 · BUYER ALERT", "headline": "Why ‘Cheaper’ CIF Quotes Cost More at Port",
     "body": "<div style='font-size:20px;color:#FDBA74;font-weight:700;'>EXW · FOB · CIF — Where China Importers Lose Margin</div>",
     "sub": "The cheapest CIF quote from China often becomes your most expensive shipment at destination.", "accent": "#E07A3A"},
    {"tag": "EXW · EX WORKS (FACTORY DOOR)", "headline": "Buyer Handles Loading & China Export Customs",
     "body": "<div style='font-size:20px;color:#CBD5E1;font-weight:600;'>Without a local China agent, bottlenecks start at the gate.</div>",
     "sub": "Under ICC Incoterms 2020, EXW puts loading and China export customs directly on the buyer.", "accent": "#93C5FD"},
    {"tag": "FOB · FREE ON BOARD (CONTROL ✓)", "headline": "Seller Clears Export & Loads On Board",
     "body": "<div style='font-size:20px;color:#BFDBFE;font-weight:700;'>You pick the forwarder & lock destination charges upfront.</div>",
     "sub": "With FOB, your supplier loads on board while you control the forwarder and destination fees.", "accent": "#3B82F6"},
    {"tag": "THE CIF TRAP · RISK & RELEASE FEES", "headline": "Risk Passes at China Port + Clause C Min.",
     "body": "<div style='font-size:20px;color:#FDBA74;font-weight:700;'>“$0 Freight” offers often hide steep DTHC, CISF & DO fees.</div>",
     "sub": "On CIF, risk still transfers at the Chinese port — and rock-bottom freight hides DTHC & CISF fees.", "accent": "#E07A3A"},
]

def assemble_reel(lang, vo_raw, atempo):
    vo_clean = os.path.join(REELS, f"vo-{lang}-clean.wav")
    run(f'ffmpeg -y -i "{vo_raw}" -af "silenceremove=start_periods=1:start_silence=0.1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.1:start_threshold=-45dB,areverse,atempo={atempo}" -ar 44100 -ac 2 "{vo_clean}"')
    vo_dur = probe_dur(vo_clean)
    end_dur = 2.6
    vid_dur = vo_dur + 0.35
    seg_dur = (vid_dur + 3 * 0.45) / 4.0
    segs = []
    for idx, clip in enumerate(CLIPS):
        cdur = probe_dur(clip)
        seg_out = os.path.join(OV, f"{lang}-seg-{idx}.mp4")
        loop_opt = "-stream_loop -1" if cdur < seg_dur + 0.5 else ""
        run(f'ffmpeg -y {loop_opt} -i "{clip}" -t {seg_dur:.3f} -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=contrast=1.06:saturation=0.90:brightness=-0.06,colorbalance=bs=0.06:bm=0.04:rs=0.02" -an -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p "{seg_out}"')
        segs.append(seg_out)
    o1 = seg_dur - 0.45
    o2 = o1 + seg_dur - 0.45
    o3 = o2 + seg_dur - 0.45
    bg_mp4 = os.path.join(REELS, f"bg-{lang}.mp4")
    run(f'ffmpeg -y -i "{segs[0]}" -i "{segs[1]}" -i "{segs[2]}" -i "{segs[3]}" -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.45:offset={o1:.3f}[v01];[v01][2:v]xfade=transition=fade:duration=0.45:offset={o2:.3f}[v02];[v02][3:v]xfade=transition=fade:duration=0.45:offset={o3:.3f},trim=0:{vid_dur:.3f},setpts=PTS-STARTPTS[vout]" -map "[vout]" -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p "{bg_mp4}"')

    slot = vid_dur / 4.0
    ov_in = " ".join(f'-i "{os.path.join(OV, f"{lang}-scene-{i}.png")}"' for i in range(1, 5))
    brand = os.path.join(OV, "brand-mark.png")
    end_png = os.path.join(OV, f"{lang}-endcard.png")
    main_v = os.path.join(OV, f"{lang}-main.mp4")
    fc = (
        f"[0:v][1:v]overlay=0:0:enable='between(t,0,{slot:.3f})'[v1];"
        f"[v1][2:v]overlay=0:0:enable='between(t,{slot:.3f},{slot*2:.3f})'[v2];"
        f"[v2][3:v]overlay=0:0:enable='between(t,{slot*2:.3f},{slot*3:.3f})'[v3];"
        f"[v3][4:v]overlay=0:0:enable='between(t,{slot*3:.3f},{vid_dur:.3f})'[v4];"
        f"[v4][5:v]overlay=0:0[v5];"
        f"[6:v]scale=1080:1920,fps=30,trim=0:{end_dur:.3f},setpts=PTS-STARTPTS[vend];"
        f"[v5][vend]concat=n=2:v=1:a=0[vfinal]"
    )
    run(f'ffmpeg -y -i "{bg_mp4}" {ov_in} -i "{brand}" -loop 1 -t {end_dur:.3f} -i "{end_png}" -filter_complex "{fc}" -map "[vfinal]" -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p "{main_v}"')

    total_dur = vid_dur + end_dur
    out_mp4 = os.path.join(REELS, f"2027-01-01-reel-incoterms-{lang}.mp4")
    story_mp4 = os.path.join(REELS, f"2027-01-01-reel-incoterms-{lang}-story.mp4")
    cover_jpg = os.path.join(REELS, f"2027-01-01-reel-incoterms-{lang}-cover.jpg")

    af = (
        f"[1:a]apad=whole_dur={total_dur:.3f}[vo];"
        f"[2:a]atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,volume=0.14,afade=t=in:st=0:d=0.6,afade=t=out:st={total_dur-1.2:.3f}:d=1.2[bg];"
        f"[vo][bg]amix=inputs=2:duration=first:dropout_transition=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
    )
    run(f'ffmpeg -y -i "{main_v}" -i "{vo_clean}" -stream_loop -1 -i "{MUSIC}" -filter_complex "{af}" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "{out_mp4}"')
    run(f'cp "{out_mp4}" "{story_mp4}"')
    run(f'ffmpeg -y -ss 1.5 -i "{out_mp4}" -frames:v 1 -q:v 2 "{cover_jpg}"')
    print(f"Built {out_mp4} ({total_dur:.2f}s)")

def main():
    overlays_only = "--overlays-only" in sys.argv
    os.makedirs(OV, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        make_brand_overlay(page)
        for lang, scs in (("fa", SCENES_FA), ("en", SCENES_EN)):
            for i, sc in enumerate(scs, 1):
                make_scene_overlay(page, lang, i, sc["tag"], sc["headline"], sc["body"], sc["sub"], sc["accent"])
            make_end_card(page, lang)
        browser.close()
    print("All 11 Reel overlay PNGs rendered cleanly!")
    if not overlays_only:
        assemble_reel("fa", os.path.join(REELS, "vo-fa.wav"), 1.08)
        assemble_reel("en", os.path.join(REELS, "vo-en.wav"), 1.05)

if __name__ == "__main__":
    main()
