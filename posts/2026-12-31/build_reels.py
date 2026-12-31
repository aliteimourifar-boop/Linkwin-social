#!/usr/bin/env python3
"""2026-12-31 — Assemble FA & EN Reels (+ FA Story re-encode & covers).
Art direction: Architectural Titanium & Electric Teal.
Strict horizontal centering: cards & subtitles span x=162..918 (width 756, center 540).
All-white LinkWin mark at lower-left (88, 1478, seal 50px, 66% opacity, drop-shadow only).
Audio: Google AI Studio Gemini 3.8 Flash TTS (Orus) + Arulo "Infinity" (Mixkit 440), -14.0 LUFS, TP < -1 dBTP.
"""
import os, sys, json, re, subprocess
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature

BASE = os.path.join(ROOT, "posts/2026-12-31")
REELS = os.path.join(BASE, "reels")
MEDIA = os.path.join(REELS, "media")
OV = os.path.join(REELS, "overlays")
os.makedirs(OV, exist_ok=True)
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

CLIPS = [
    os.path.join(MEDIA, "mixkit-47257-robot-production-line.mp4"),
    os.path.join(MEDIA, "mixkit-22032-engineering-staff-factory.mp4"),
    os.path.join(MEDIA, "mixkit-20770-parcels-conveyor-belt.mp4"),
    os.path.join(MEDIA, "mixkit-17675-mechanical-machinery.mp4"),
]
MUSIC = os.path.join(MEDIA, "mixkit-440-infinity-arulo.mp3")

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"CMD FAILED ({r.returncode}): {cmd}\n{r.stderr[-1500:]}")
    return r.stdout + r.stderr

def probe_dur(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path],
        text=True
    ).strip()
    return float(out)

def font_css():
    s = ""
    for wt, name in [(400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold")]:
        s += f"@font-face{{font-family:'Vazirmatn';src:url('file://{BASE}/assets/Vazirmatn-{name}.ttf');font-weight:{wt};}}\n"
    s += f"""
    @font-face{{font-family:'Outfit';src:url('file://{ROOT}/fonts/outfit/Outfit-VariableFont_wght.ttf');font-weight:100 900;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/lib/ibm-plex-sans-latin-400-normal.woff2');font-weight:400;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/ibm-plex-sans/IBMPlexSans-Medium.ttf');font-weight:500;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/inter-latin-700-normal.woff2');font-weight:700;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/inter-latin-800-normal.woff2');font-weight:800;}}
    """
    return s

def render_overlay_png(page, html, out_png, transparent=True):
    page.set_viewport_size({"width": 1080, "height": 1920})
    page.set_content(html, wait_until="load")
    page.evaluate("document.fonts.ready")
    page.screenshot(path=out_png, omit_background=transparent)

def make_brand_overlay(page):
    # All-white (#F6F3EC, 66% opacity, drop-shadow only, left 88px, top 1478px, seal height 50px)
    sig = signature()
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {MARK_CSS}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative;}}
    .lw-wrap{{
      position:absolute; left:88px; top:1478px;
      --lw-sig-h: 50px;
      --lw-seal: #F6F3EC;
      --lw-ink: #F6F3EC;
      opacity: 0.66;
      filter: drop-shadow(0 2px 6px rgba(0,0,0,0.55));
    }}
    </style></head><body><div class="lw-wrap">{sig}</div></body></html>"""
    out = os.path.join(OV, "brand-mark.png")
    render_overlay_png(page, html, out, transparent=True)
    return out

def make_scene_overlay(page, lang, idx, tag, headline, metrics_html, sub_text, accent="#14B8A6"):
    fa = (lang == "fa")
    html = f"""<!doctype html><html lang="{lang}" dir="{'rtl' if fa else 'ltr'}"><head><meta charset="utf-8"><style>
    {font_css()}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{
      width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative;
      font-family:{'"Vazirmatn",sans-serif' if fa else '"IBMPlexSans",sans-serif'};
      direction:{'rtl' if fa else 'ltr'};
      -webkit-font-smoothing:antialiased;
    }}
    .display{{font-family:{'"Vazirmatn",sans-serif' if fa else '"Outfit",sans-serif'};letter-spacing:{'0' if fa else '-0.02em'};}}
    .mono{{font-variant-numeric:tabular-nums;letter-spacing:0;}}
    /* STRICT HORIZONTAL CENTERING: x=162..918, width=756px, center=540px, equal 162px L/R margins */
    .top-card{{
      position:absolute; left:162px; top:305px; width:756px;
      background:rgba(15,23,42,0.84);
      backdrop-filter:blur(12px);
      border:1.5px solid rgba(203,213,225,0.32);
      border-top:6px solid {accent};
      border-radius:20px;
      padding:28px 32px;
      color:#F8FAFC;
      box-shadow:0 18px 44px rgba(0,0,0,0.42);
    }}
    .tag{{
      display:inline-block; background:{accent}; color:#0F172A;
      font-size:18px; font-weight:800; padding:6px 16px; border-radius:8px; margin-bottom:14px;
    }}
    .h1{{font-size:{'36px' if fa else '34px'};font-weight:800;line-height:{'1.32' if fa else '1.18'};margin-bottom:16px;color:#FFFFFF;}}
    .sub-box{{
      position:absolute; left:162px; top:1185px; width:756px;
      background:rgba(15,23,42,0.90);
      border:1.5px solid rgba(20,184,166,0.48);
      border-radius:16px;
      padding:20px 26px;
      color:#FFFFFF;
      font-size:{'27px' if fa else '25px'};
      font-weight:700;
      line-height:{'1.48' if fa else '1.36'};
      text-align:center;
      box-shadow:0 12px 32px rgba(0,0,0,0.45);
    }}
    </style></head><body>
      <div class="top-card">
        <div class="tag">{tag}</div>
        <div class="display h1">{headline}</div>
        {metrics_html}
      </div>
      <div class="sub-box">{sub_text}</div>
    </body></html>"""
    out = os.path.join(OV, f"{lang}-scene-{idx}.png")
    render_overlay_png(page, html, out, transparent=True)
    return out

def make_end_card(page, lang):
    fa = (lang == "fa")
    sig = signature()
    if fa:
        tag = "گزارش رسمی NBS · ۳۱ دسامبر ۲۰۲۶"
        h1 = "پیش از تایید پیش‌فاکتور جدید،<br>با دادهٔ رسمی چانه‌زنی کنید."
        cta1 = "سیو کن برای سفارش بعدی · بفرست برای همکارت"
        cta2 = "استعلام مستقیم از کارخانه‌های چین"
    else:
        tag = "OFFICIAL NBS DATA · 31 DEC 2026"
        h1 = "Walk Into Your Q1 Quotes<br>With Official Factory Data."
        cta1 = "SAVE THIS CHECKLIST · SHARE WITH YOUR TEAM"
        cta2 = "Direct China Sourcing & QC from Guangzhou"

    html = f"""<!doctype html><html lang="{lang}" dir="{'rtl' if fa else 'ltr'}"><head><meta charset="utf-8"><style>
    {font_css()}{MARK_CSS}
    *{{margin:0;padding:0;box-sizing:border-box;}}
    html,body{{
      width:1080px;height:1920px;background:#0F172A;overflow:hidden;position:relative;
      font-family:{'"Vazirmatn",sans-serif' if fa else '"IBMPlexSans",sans-serif'};
      direction:{'rtl' if fa else 'ltr'};
      color:#FFFFFF;
    }}
    .grid{{
      position:absolute;inset:0;
      background-image:linear-gradient(to right,rgba(255,255,255,0.045) 1px,transparent 1px),
                       linear-gradient(to bottom,rgba(255,255,255,0.045) 1px,transparent 1px);
      background-size:60px 60px;
    }}
    .card{{
      position:absolute; left:162px; top:560px; width:756px;
      background:rgba(30,41,59,0.88);
      border:1.5px solid rgba(203,213,225,0.28);
      border-top:7px solid #14B8A6;
      border-radius:24px;
      padding:46px 40px;
      text-align:center;
      display:flex;flex-direction:column;align-items:center;gap:24px;
    }}
    .display{{font-family:{'"Vazirmatn",sans-serif' if fa else '"Outfit",sans-serif'};}}
    .lw-end{{--lw-sig-h:52px;--lw-seal:#5EEAD4;--lw-ink:#FFFFFF;}}
    </style></head><body>
      <div class="grid"></div>
      <div class="card">
        <div class="lw-end">{sig}</div>
        <div style="background:#0D9488;color:#FFFFFF;padding:8px 20px;border-radius:8px;font-size:18px;font-weight:800;">{tag}</div>
        <div class="display" style="font-size:{'40px' if fa else '38px'};font-weight:800;line-height:1.28;">{h1}</div>
        <div style="background:#F59E0B;color:#0F172A;padding:12px 24px;border-radius:12px;font-size:19px;font-weight:800;width:100%;">{cta1}</div>
        <div style="font-size:20px;color:#CBD5E1;font-weight:600;">{cta2}</div>
        <div style="font-size:32px;font-weight:800;color:#5EEAD4;letter-spacing:0.02em;" dir="ltr">linkwinco.com</div>
      </div>
    </body></html>"""
    out = os.path.join(OV, f"{lang}-endcard.png")
    render_overlay_png(page, html, out, transparent=False)
    return out

def build_one_reel(lang, vo_raw, atempo, scenes, page, brand_png):
    # 1. Prep voiceover: trim silence + slight tempo boost for crisp pacing
    vo_clean = os.path.join(REELS, f"vo-{lang}-clean.wav")
    run(f'ffmpeg -y -i "{vo_raw}" -af "silenceremove=start_periods=1:start_silence=0.1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.1:start_threshold=-45dB,areverse,atempo={atempo}" -ar 44100 -ac 2 "{vo_clean}"')
    vo_dur = probe_dur(vo_clean)
    end_dur = 2.6
    total_dur = vo_dur + end_dur + 0.35
    print(f"[{lang}] VO clean dur={vo_dur:.2f}s, total_dur={total_dur:.2f}s")

    # 2. Render scene overlay PNGs & end card
    scene_pngs = []
    for i, sc in enumerate(scenes, 1):
        p = make_scene_overlay(page, lang, i, sc["tag"], sc["headline"], sc["metrics"], sc["sub"], sc["accent"])
        scene_pngs.append(p)
    end_png = make_end_card(page, lang)

    # 3. Build graded 1080x1920 background video from 4 Mixkit clips with 0.45s crossfades
    vid_dur = vo_dur + 0.35
    seg_dur = (vid_dur + 3 * 0.45) / 4.0
    bg_mp4 = os.path.join(REELS, f"bg-{lang}.mp4")
    # Prepare 4 normalized segments
    segs = []
    for idx, clip in enumerate(CLIPS):
        cdur = probe_dur(clip)
        seg_out = os.path.join(OV, f"{lang}-seg-{idx}.mp4")
        loop_opt = "-stream_loop -1" if cdur < seg_dur + 0.5 else ""
        run(f'ffmpeg -y {loop_opt} -i "{clip}" -t {seg_dur:.3f} -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=contrast=1.06:saturation=0.86:brightness=-0.05,colorbalance=bs=0.05:bm=0.04:gs=0.03" -an -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p "{seg_out}"')
        segs.append(seg_out)

    end_seg = os.path.join(OV, f"{lang}-seg-end.mp4")
    run(f'ffmpeg -y -loop 1 -framerate 30 -i "{end_png}" -t {end_dur+0.6:.3f} -vf "fps=30,format=yuv420p" -an -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p "{end_seg}"')
    # Xfade 4 segments + append end card
    o1 = seg_dur - 0.45
    o2 = o1 + seg_dur - 0.45
    o3 = o2 + seg_dur - 0.45
    o4 = vid_dur - 0.45
    fc = (
        f"[0:v]fps=30,settb=1/30000,format=yuv420p[s0];"
        f"[1:v]fps=30,settb=1/30000,format=yuv420p[s1];"
        f"[2:v]fps=30,settb=1/30000,format=yuv420p[s2];"
        f"[3:v]fps=30,settb=1/30000,format=yuv420p[s3];"
        f"[4:v]fps=30,settb=1/30000,format=yuv420p[vend];"
        f"[s0][s1]xfade=transition=fade:duration=0.45:offset={o1:.3f}[v01];"
        f"[v01][s2]xfade=transition=fade:duration=0.45:offset={o2:.3f}[v02];"
        f"[v02][s3]xfade=transition=fade:duration=0.45:offset={o3:.3f}[vbase];"
        f"[vbase][vend]xfade=transition=fade:duration=0.45:offset={o4:.3f}[vfull]"
    )

    # Overlay scene cards timed proportionally across vo_dur + persistent brand mark during footage
    n_sc = len(scene_pngs)
    # Use custom weights for each scene
    weights = [sc["w"] for sc in scenes]
    wsum = sum(weights)
    t_cur = 0.0
    ov_inputs = ""
    ov_chain = "[vfull]"
    inp_idx = 5
    for i, (spng, w) in enumerate(zip(scene_pngs, weights)):
        t_next = t_cur + (vo_dur * (w / wsum))
        ov_inputs += f' -loop 1 -i "{spng}"'
        nxt = f"[vo{i}]"
        ov_chain += f"[{inp_idx}:v]overlay=0:0:enable='between(t,{t_cur:.3f},{t_next:.3f})'{nxt};"
        ov_chain += nxt
        t_cur = t_next
        inp_idx += 1

    # Add lower-left all-white LinkWin mark during footage (0 to vid_dur - 0.3)
    ov_inputs += f' -loop 1 -i "{brand_png}"'
    ov_chain += f"[{inp_idx}:v]overlay=0:0:enable='between(t,0.0,{vid_dur-0.35:.3f})'[vout]"

    video_only = os.path.join(REELS, f"video-only-{lang}.mp4")
    run(
        f'ffmpeg -y -i "{segs[0]}" -i "{segs[1]}" -i "{segs[2]}" -i "{segs[3]}" '
        f'-i "{end_seg}" {ov_inputs} '
        f'-filter_complex "{fc};{ov_chain}" -map "[vout]" -t {total_dur:.3f} '
        f'-c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p "{video_only}"'
    )

    # 4. Mix VO + Arulo "Infinity" music ducked cleanly, then 2-pass loudnorm to -14.0 LUFS, TP -1.5 dBTP
    raw_mix = os.path.join(REELS, f"mix-raw-{lang}.wav")
    fade_out_start = max(1.0, total_dur - 1.8)
    run(
        f'ffmpeg -y -i "{vo_clean}" -stream_loop -1 -i "{MUSIC}" '
        f'-filter_complex "[0:a]adelay=150|150,apad=whole_dur={total_dur:.3f},volume=1.0[vo];'
        f'[1:a]atrim=duration={total_dur:.3f},afade=t=in:st=0:d=0.7,afade=t=out:st={fade_out_start:.3f}:d=1.7,volume=0.16[mus];'
        f'[vo][mus]amix=inputs=2:duration=first:dropout_transition=2:normalize=0[m]" '
        f'-map "[m]" -ar 44100 -ac 2 "{raw_mix}"'
    )

    # Pass 1 loudnorm measure
    m_out = run(f'ffmpeg -y -i "{raw_mix}" -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null -')
    jmatch = re.findall(r'\{[^{}]*"input_i"[^{}]*\}', m_out, re.S)
    stats = json.loads(jmatch[-1])
    norm_wav = os.path.join(REELS, f"mix-norm-{lang}.wav")
    run(
        f'ffmpeg -y -i "{raw_mix}" -af "loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:'
        f'measured_I={stats["input_i"]}:measured_LRA={stats["input_lra"]}:'
        f'measured_TP={stats["input_tp"]}:measured_thresh={stats["input_thresh"]}:'
        f'offset={stats["target_offset"]}" -ar 44100 -ac 2 "{norm_wav}"'
    )
    # Verify final loudness
    v_out = run(f'ffmpeg -y -i "{norm_wav}" -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null -')
    vstats = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', v_out, re.S)[-1])
    print(f"[{lang}] FINAL AUDIO: I={vstats['input_i']} LUFS, TP={vstats['input_tp']} dBTP")

    # 5. Mux final Reel MP4 + Cover JPG + Story re-encode
    final_mp4 = os.path.join(REELS, f"2026-12-31-reel-china-pmi-{lang}.mp4")
    run(
        f'ffmpeg -y -i "{video_only}" -i "{norm_wav}" '
        f'-c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart -shortest "{final_mp4}"'
    )
    cover_jpg = os.path.join(REELS, f"2026-12-31-reel-china-pmi-{lang}-cover.jpg")
    run(f'ffmpeg -y -ss 1.2 -i "{final_mp4}" -frames:v 1 -q:v 2 "{cover_jpg}"')

    story_mp4 = os.path.join(REELS, f"2026-12-31-reel-china-pmi-{lang}-story.mp4")
    run(
        f'ffmpeg -y -i "{final_mp4}" -c:v libx264 -b:v 5000k -maxrate 5500k -bufsize 10000k '
        f'-pix_fmt yuv420p -c:a aac -b:a 128k -ar 44100 -movflags +faststart "{story_mp4}"'
    )

    # Extract 3 QC frames (early, mid, endcard)
    for tag_f, ts in [("early", 1.8), ("mid", vo_dur * 0.52), ("end", total_dur - 1.2)]:
        run(f'ffmpeg -y -ss {ts:.2f} -i "{final_mp4}" -frames:v 1 -q:v 2 "{OV}/qc-{lang}-{tag_f}.jpg"')

    return {"mp4": final_mp4, "story": story_mp4, "cover": cover_jpg, "dur": probe_dur(final_mp4), "lufs": vstats["input_i"], "tp": vstats["input_tp"]}

def main():
    fa_scenes = [
        {
            "w": 1.15, "accent": "#14B8A6",
            "tag": "گزارش رسمی NBS · دسامبر ۲۰۲۶",
            "headline": "تولید کارخانه‌های چین بالا رفت، قیمت درب کارخانه پایین آمد!",
            "metrics": '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;"><div style="background:rgba(20,184,166,0.18);border:1px solid #14B8A6;border-radius:12px;padding:14px 18px;"><div style="font-size:17px;color:#5EEAD4;font-weight:700;">شاخص تولید</div><div class="display mono" style="font-size:52px;font-weight:800;color:#fff;">۵۱.۲ ↑</div></div><div style="background:rgba(245,158,11,0.18);border:1px solid #F59E0B;border-radius:12px;padding:14px 18px;"><div style="font-size:17px;color:#FCD34D;font-weight:700;">قیمت درب کارخانه</div><div class="display mono" style="font-size:52px;font-weight:800;color:#fff;">۴۵.۲ ↓</div></div></div>',
            "sub": "آمار رسمی امروز ادارهٔ ملی آمار چین منتشر شد: تولید ۵۱.۲ و قیمت درب کارخانه ۴۵.۲!",
        },
        {
            "w": 1.35, "accent": "#F59E0B",
            "tag": "شکاف هزینه و تولید · آستانه ۵۰.۰",
            "headline": "کارخانه‌های بزرگ ۵۰.۸ · افت هزینهٔ مواد اولیه",
            "metrics": '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;text-align:center;"><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:15px;color:#5EEAD4;font-weight:700;">کارخانه بزرگ</div><div class="display mono" style="font-size:38px;font-weight:800;">۵۰.۸</div></div><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:15px;color:#FCD34D;font-weight:700;">مواد اولیه</div><div class="display mono" style="font-size:38px;font-weight:800;">۴۷.۱</div></div><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:15px;color:#FCD34D;font-weight:700;">قیمت کارخانه</div><div class="display mono" style="font-size:38px;font-weight:800;">۴۵.۲</div></div></div>',
            "sub": "کارخانه‌های بزرگ به رشد برگشتند، اما قیمت مواد اولیه به ۴۷.۱ و قیمت کارخانه به ۴۵.۲ رسید.",
        },
        {
            "w": 1.25, "accent": "#14B8A6",
            "tag": "فرصت چانه‌زنی پیش از سال نو چینی",
            "headline": "ظرفیت خالی در کارخانه‌های متوسط و کوچک",
            "metrics": '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;"><div style="background:rgba(245,158,11,0.16);border-radius:12px;padding:14px 18px;"><div style="font-size:17px;color:#FCD34D;font-weight:700;">کارخانه‌های متوسط</div><div class="display mono" style="font-size:46px;font-weight:800;">۴۸.۱ ↓</div></div><div style="background:rgba(245,158,11,0.16);border-radius:12px;padding:14px 18px;"><div style="font-size:17px;color:#FCD34D;font-weight:700;">کارخانه‌های کوچک</div><div class="display mono" style="font-size:46px;font-weight:800;">۴۷.۰ ↓</div></div></div>',
            "sub": "کارخانه‌های متوسط ۴۸.۱ و کوچک ۴۷.۰ هستند؛ یعنی ظرفیت خالی و فضای چانه‌زنی واقعی.",
        },
        {
            "w": 1.45, "accent": "#14B8A6",
            "tag": "چک‌لیست عملیاتی خریداران · Q1 2027",
            "headline": "پیش از تایید پیش‌فاکتور جدید این ۲ کار را بکنید",
            "metrics": '<div style="display:flex;flex-direction:column;gap:10px;font-size:20px;font-weight:700;"><div style="background:rgba(20,184,166,0.16);padding:12px 16px;border-radius:10px;">۱. تفکیک هزینهٔ مواد اولیه و ساخت را در پیش‌فاکتور بخواهید</div><div style="background:rgba(245,158,11,0.16);padding:12px 16px;border-radius:10px;">۲. در بخش‌های ۵۲+ (دارو و ماشین‌آلات تخصصی) زودتر زمان ببندید</div></div>',
            "sub": "این ویدیو را سیو کنید و برای استعلام مستقیم از کارخانه‌های چین به linkwinco.com سر بزنید.",
        },
    ]

    en_scenes = [
        {
            "w": 1.15, "accent": "#14B8A6",
            "tag": "OFFICIAL NBS DATA · 31 DEC 2026",
            "headline": "China Factory Output Hit 51.2 — Factory Prices Dropped to 45.2",
            "metrics": '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;"><div style="background:rgba(20,184,166,0.18);border:1px solid #14B8A6;border-radius:12px;padding:14px 18px;"><div style="font-size:16px;color:#5EEAD4;font-weight:700;">PRODUCTION</div><div class="display mono" style="font-size:52px;font-weight:800;color:#fff;">51.2 ↑</div></div><div style="background:rgba(245,158,11,0.18);border:1px solid #F59E0B;border-radius:12px;padding:14px 18px;"><div style="font-size:16px;color:#FCD34D;font-weight:700;">FACTORY-GATE</div><div class="display mono" style="font-size:52px;font-weight:800;color:#fff;">45.2 ↓</div></div></div>',
            "sub": "Today's official December 2026 NBS data gives Q1 buyers real negotiation leverage.",
        },
        {
            "w": 1.35, "accent": "#F59E0B",
            "tag": "EXPANSION VS. INPUT COSTS",
            "headline": "Large Plants 50.8 · High-Tech 50.4 · Inputs 47.1",
            "metrics": '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;text-align:center;"><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:14px;color:#5EEAD4;font-weight:700;">LARGE PLANTS</div><div class="display mono" style="font-size:38px;font-weight:800;">50.8</div></div><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:14px;color:#5EEAD4;font-weight:700;">HIGH-TECH</div><div class="display mono" style="font-size:38px;font-weight:800;">50.4</div></div><div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px;"><div style="font-size:14px;color:#FCD34D;font-weight:700;">RAW MATERIALS</div><div class="display mono" style="font-size:38px;font-weight:800;">47.1</div></div></div>',
            "sub": "Large factories returned to expansion at 50.8 while raw material costs eased to 47.1.",
        },
        {
            "w": 1.25, "accent": "#14B8A6",
            "tag": "PRE-CHINESE NEW YEAR LEVERAGE",
            "headline": "Open Capacity at Medium & Small Manufacturers",
            "metrics": '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;"><div style="background:rgba(245,158,11,0.16);border-radius:12px;padding:14px 18px;"><div style="font-size:16px;color:#FCD34D;font-weight:700;">MEDIUM PLANTS</div><div class="display mono" style="font-size:46px;font-weight:800;">48.1 ↓</div></div><div style="background:rgba(245,158,11,0.16);border-radius:12px;padding:14px 18px;"><div style="font-size:16px;color:#FCD34D;font-weight:700;">SMALL PLANTS</div><div class="display mono" style="font-size:46px;font-weight:800;">47.0 ↓</div></div></div>',
            "sub": "Medium (48.1) and small (47.0) factories have open capacity and room to negotiate.",
        },
        {
            "w": 1.45, "accent": "#14B8A6",
            "tag": "Q1 2027 BUYER ACTION CHECKLIST",
            "headline": "2 Moves Before Signing Your Next Proforma Invoice",
            "metrics": '<div style="display:flex;flex-direction:column;gap:10px;font-size:19px;font-weight:700;"><div style="background:rgba(20,184,166,0.16);padding:12px 16px;border-radius:10px;">01. Request itemized material vs. processing quotes</div><div style="background:rgba(245,158,11,0.16);padding:12px 16px;border-radius:10px;">02. Lock lead times early in &gt;52 sectors (pharma &amp; specialized equip.)</div></div>',
            "sub": "Save this checklist, share it with your sourcing team, and visit linkwinco.com.",
        },
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920, "device_scale_factor": 1})
        brand_png = make_brand_overlay(page)
        res_fa = build_one_reel("fa", os.path.join(REELS, "vo-fa.wav"), 1.14, fa_scenes, page, brand_png)
        res_en = build_one_reel("en", os.path.join(REELS, "vo-en.wav"), 1.12, en_scenes, page, brand_png)
        browser.close()

    print("SUMMARY:", json.dumps({"fa": res_fa, "en": res_en}, indent=2))

if __name__ == "__main__":
    main()
