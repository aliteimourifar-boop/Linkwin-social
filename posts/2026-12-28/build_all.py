#!/usr/bin/env python3
"""2026-12-28 shared-topic visual suite:
- @linkwinco_fa Persian Carousel (5 slides, 1080x1350 JPG)
- @linkwinco_en English Carousel (5 slides, 1080x1350 JPG)
- WeChat Moments single-image English card (1080x1440 PNG) + caption-en.txt
- X (Twitter) single-image English card (1600x900 PNG)

Topic: LCL vs FCL — Break-even CBM, W/M billing, CFS charges & Buyer's Consolidation (CFS/CY).
Art direction: Nordic Slate & Burnished Brass.
"""
import io, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

BASE = os.path.join(ROOT, "posts/2026-12-28")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
PHOTO_REL_CAROUSEL = "../../../../photos/reel-cosco-shipping-himalayas-hamburg.jpg"
PHOTO_REL_SINGLE = "../../../photos/reel-cosco-shipping-himalayas-hamburg.jpg"

CHECK_JS = r"""
() => {
  const W = innerWidth, H = innerHeight, bad = [];
  for (const el of document.querySelectorAll('body *')) {
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;
    if (r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1)
      bad.push(`${el.tagName}.${el.className}: ${Math.round(r.left)},${Math.round(r.top)},${Math.round(r.right)},${Math.round(r.bottom)}`);
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow === 'hidden')
      bad.push(`${el.tagName}.${el.className}: clipped horizontally`);
  }
  const fonts = [...document.fonts].filter(f => f.status === 'error').map(f => f.family + ' ' + f.weight);
  const imgs = [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
  return {bad, fonts, imgs};
}
"""

def common_css(lang="en", w=1080, h=1350, rel="../../../.."):
    fa = lang == "fa"
    body_font = "'LWVazir','LWInter',sans-serif" if fa else "'LWInter',sans-serif"
    head_font = "'LWVazir',sans-serif" if fa else "'Playfair Display','LWInter',serif"
    ls_head = "0" if fa else "-0.02em"
    ls_eye = "0" if fa else "0.14em"
    return f"""
<link rel="stylesheet" href="{rel}/brand/brand.css">
<link rel="stylesheet" href="{rel}/brand/fonts.css">
<style>
{MARK_CSS}
:root {{
  --bg: #F5F4F0;
  --card: #FFFFFF;
  --tint: #EAE8E1;
  --slate: #15202B;
  --slate2: #223242;
  --steel: #3A5A78;
  --brass: #A87B28;
  --brass-soft: #F6EFE0;
  --seal: #AC3E33;
  --seal-soft: #F9ECEA;
  --ink: #161F28;
  --muted: #5A6570;
  --line: rgba(21,32,43,0.13);
  --line-strong: rgba(21,32,43,0.24);
  --lw-seal: #AC3E33;
  --lw-ink: #15202B;
  --lw-sig-h: 44px;
  --lw-echo: #15202B;
  --lw-echo-op: 0.04;
}}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{w}px; height:{h}px; overflow:hidden; }}
body {{
  background: var(--bg);
  color: var(--ink);
  font-family: {body_font};
  position: relative;
  letter-spacing: 0;
  -webkit-font-smoothing: antialiased;
}}
.top-bar {{
  position:absolute; top:0; left:0; right:0; height:7px;
  background: linear-gradient(90deg, var(--brass) 0 32%, var(--slate) 32% 100%);
  z-index: 10;
}}
.page {{
  width:100%; height:100%;
  padding: 52px 62px 44px;
  display: flex; flex-direction: column;
  position: relative; z-index: 2;
}}
.folio {{
  display:flex; justify-content:space-between; align-items:center;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--line-strong);
  font-size: 15px; font-weight: 600; color: var(--muted);
  letter-spacing: {ls_eye};
}}
.folio .tag {{ color: var(--brass); font-weight: 700; }}
.eyebrow {{
  font-size: 16px; font-weight: 700; color: var(--brass);
  letter-spacing: {ls_eye}; margin-top: 26px; margin-bottom: 10px;
  text-transform: uppercase;
}}
h1, h2 {{
  font-family: {head_font};
  color: var(--slate);
  letter-spacing: {ls_head};
  font-weight: 700;
}}
.slide-h2 {{
  font-size: {'44px' if fa else '46px'};
  line-height: {'1.28' if fa else '1.12'};
  margin-bottom: 14px;
}}
.lead {{
  font-size: {'22px' if fa else '21px'};
  line-height: {'1.62' if fa else '1.48'};
  color: var(--muted);
  margin-bottom: 24px;
}}
.lat {{ direction:ltr; unicode-bidi:isolate; font-family:'LWInter',sans-serif; }}
.mono {{ font-family:'LWInter',sans-serif; font-variant-numeric: tabular-nums; }}
.footer {{
  margin-top: auto;
  padding-top: 18px;
  border-top: 1px solid var(--line-strong);
  display:flex; justify-content:space-between; align-items:center;
}}
.page-num {{
  display:flex; align-items:center; gap:14px;
  font-size: 16px; font-weight: 700; color: var(--slate);
}}
.page-num .swipe {{
  color: var(--brass); font-size: 15px; font-weight: 700;
  letter-spacing: {ls_eye};
}}
.card {{
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 24px 26px;
}}
.card-dark {{
  background: var(--slate);
  color: #F5F4F0;
  border-radius: 14px;
  padding: 24px 28px;
}}
.badge {{
  display:inline-block; padding: 5px 12px; border-radius: 6px;
  font-size: 14px; font-weight: 700; letter-spacing: {ls_eye};
}}
.badge-brass {{ background: var(--brass-soft); color: #7C5816; border: 1px solid rgba(168,123,40,0.3); }}
.badge-seal {{ background: var(--seal-soft); color: var(--seal); border: 1px solid rgba(172,62,51,0.28); }}
.badge-slate {{ background: rgba(21,32,43,0.08); color: var(--slate); }}
</style>
"""

def wrap(html_body, lang="en", w=1080, h=1350, rel="../../../.."):
    d = "rtl" if lang == "fa" else "ltr"
    return f'<!doctype html><html lang="{lang}" dir="{d}"><head><meta charset="utf-8">{common_css(lang, w, h, rel)}</head><body><div class="top-bar"></div>{html_body}</body></html>'

# ==============================================================================
# CAROUSEL SLIDE BUILDERS (FA & EN)
# ==============================================================================
def build_carousel_slides(lang):
    fa = lang == "fa"
    folio_l = "لینک‌وین تریدینگ · راهنمای حمل دریایی" if fa else "LINKWIN TRADING · OCEAN FREIGHT BRIEF"
    folio_r = "۷ دی ۱۴۰۵" if fa else "28 DEC 2026"
    swipe_txt = "ورق بزنید ←" if fa else "SWIPE →"
    slides = []

    # --- SLIDE 1: COVER ---
    if fa:
        s1_kicker = "تصمیم کلیدی در حمل دریایی از چین"
        s1_h1 = "خرده‌بار (LCL) یا کانتینر دربست (FCL)؟<br>چه زمانی بار اشتراکی گران‌تر می‌شود؟"
        s1_sub = "مرز ۱۵ متر مکعب، فرمول W/M و هزینه‌های انبار CFS در مقصد (استاندارد مرسک و DCSA)."
        s1_pills = [("مرز سربه‌سر", "۱۵ تا ۲۰ CBM"), ("فرمول کرایه LCL", "۱ CBM = ۱٬۰۰۰ کیلوگرم"), ("راهکار چندتأمین‌کننده", "تجمیع CFS / CY")]
        s1_num = "۰۱ / ۰۵"
    else:
        s1_kicker = "CHINA OCEAN FREIGHT DECISION GUIDE"
        s1_h1 = "LCL or FCL?<br>When sharing a container costs more"
        s1_sub = "The 15 CBM break-even zone, W/M billing math, and destination CFS fees — verified from Maersk & DCSA."
        s1_pills = [("BREAK-EVEN ZONE", "15–20 CBM"), ("LCL BILLING RULE", "1 CBM = 1,000 kg"), ("MULTI-SUPPLIER MOVE", "CFS / CY Consolidation")]
        s1_num = "01 / 05"

    pills_html = "".join(
        f'<div style="flex:1;background:rgba(255,255,255,0.94);border:1px solid rgba(21,32,43,0.12);border-top:3px solid var(--brass);border-radius:10px;padding:14px 16px;">'
        f'<div style="font-size:13px;font-weight:700;color:var(--muted);margin-bottom:5px;">{k}</div>'
        f'<div style="font-size:{"19px" if fa else "18px"};font-weight:800;color:var(--slate);">{v}</div></div>'
        for k, v in s1_pills
    )

    s1 = f"""
    <div class="page">
      <div class="folio"><span class="tag">{folio_l}</span><span>{folio_r}</span></div>
      <div style="margin-top:26px;position:relative;height:630px;border-radius:16px;overflow:hidden;border:1px solid var(--line-strong);">
        <img src="{PHOTO_REL_CAROUSEL}" style="width:100%;height:100%;object-fit:cover;object-position:50% 48%;filter:contrast(1.06) saturate(0.92);">
        <div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(21,32,43,0.10) 0%, rgba(21,32,43,0.22) 55%, rgba(21,32,43,0.72) 100%);"></div>
        <div style="position:absolute;bottom:20px;left:22px;right:22px;display:flex;gap:12px;">
          {pills_html}
        </div>
      </div>
      <div style="margin-top:28px;">
        <div style="font-size:16px;font-weight:700;color:var(--brass);margin-bottom:10px;">{s1_kicker}</div>
        <h1 style="font-size:{'44px' if fa else '50px'};line-height:{'1.32' if fa else '1.08'};margin-bottom:16px;">{s1_h1}</h1>
        <p style="font-size:{'22px' if fa else '21px'};line-height:{'1.62' if fa else '1.48'};color:var(--muted);">{s1_sub}</p>
      </div>
      <div class="footer">
        {signature()}
        <div class="page-num"><span class="swipe">{swipe_txt}</span><span>{s1_num}</span></div>
      </div>
    </div>
    """
    slides.append(wrap(s1, lang))

    # --- SLIDE 2: BREAK-EVEN ZONE ---
    if fa:
        s2_eye = "۰۲ · مرز حجمی تصمیم"
        s2_h2 = "زیر ۱۵ متر مکعب برای LCL؛<br>از ۱۵ تا ۲۰ متر مکعب، FCL به‌صرفه‌تر است"
        s2_lead = "حتی اگر یک کانتینر ۲۰ فوت ۱۰۰٪ پر نشود، نرخ ثابت FCL اغلب از جمع کرایهٔ متر مکعبی و هزینه‌های محلی LCL کمتر می‌شود."
        z1_t, z1_s = "۰ تا ۱۲ CBM", "مناسب خرده‌بار (LCL)"
        z2_t, z2_s = "۱۲ تا ۱۸ CBM", "منطقهٔ استعلام دوگانه"
        z3_t, z3_s = "۱۵ تا ۲۰+ CBM", "کانتینر دربست ۲۰ فوت"
        lcl_title = "خرده‌بار اشتراکی (LCL)"
        lcl_pts = [
            "فضای کانتینر بین چند خریدار تقسیم می‌شود؛ مناسب بار زیر ۱۵ متر مکعب یا ۲ تا ۳ پالت.",
            "نرخ‌گذاری بر اساس متر مکعب (CBM) یا فرمول W/M.",
            "سقف رزرو LCL در مرسک: حداکثر ۶۰ CBM و ۲۰٬۰۰۰ کیلوگرم (هر بسته حداکثر ۵۶۰×۲۳۰×۲۲۵ سانتی‌متر)."
        ]
        fcl_title = "کانتینر دربست (FCL)"
        fcl_pts = [
            "کل کانتینر اختصاصی یک خریدار است؛ مناسب بار ۱۵ تا ۲۰ CBM به بالا.",
            "کرایهٔ مقطوع به ازای هر کانتینر (۲۰ فوت، ۴۰ فوت یا های‌کیوب) با هزینهٔ کمتر به ازای هر واحد کالا.",
            "مهروموم‌شده از مبدأ تا مقصد؛ مناسب بار حساس، ارزشمند یا زمان‌محور."
        ]
        s2_num = "۰۲ / ۰۵"
    else:
        s2_eye = "02 · THE VOLUME THRESHOLD"
        s2_h2 = "Under 15 CBM favors LCL.<br>Past 15–20 CBM, book FCL."
        s2_lead = "Even when a 20ft container is not 100% full, a flat FCL rate often beats per-CBM freight plus LCL local fees."
        z1_t, z1_s = "0–12 CBM", "LCL sweet spot"
        z2_t, z2_s = "12–18 CBM", "Dual-quote zone"
        z3_t, z3_s = "15–20+ CBM", "20ft FCL wins"
        lcl_title = "Less-than-Container Load (LCL)"
        lcl_pts = [
            "Multiple shippers share one container; positioned by Maersk for loads under ~15 CBM or 2–3 pallets.",
            "Priced per cubic meter (CBM) or per W/M revenue ton, whichever is higher.",
            "Maersk LCL booking cap: 60 CBM and 20,000 kg (single package max 560 × 230 × 225 cm)."
        ]
        fcl_title = "Full-Container Load (FCL)"
        fcl_pts = [
            "One shipper uses the entire box; Maersk positions FCL from ~15–20 CBM upward.",
            "Flat rate per container (20ft, 40ft, or 40ft HC) — lower landed cost per unit at scale.",
            "Sealed from stuffing to delivery; ideal for fragile, high-value, or deadline-driven cargo."
        ]
        s2_num = "02 / 05"

    def pt_list(pts, dot_color):
        return "".join(
            f'<div style="display:flex;gap:12px;align-items:flex-start;margin-bottom:14px;font-size:{"18.5px" if fa else "17.5px"};line-height:{"1.58" if fa else "1.46"};color:var(--ink);">'
            f'<span style="width:8px;height:8px;border-radius:50%;background:{dot_color};flex:none;margin-top:11px;"></span><span>{p}</span></div>'
            for p in pts
        )

    s2 = f"""
    <div class="page">
      {echo("left" if fa else "right", bottom="-110px", inset="-90px")}
      <div class="folio"><span class="tag">{folio_l}</span><span>{folio_r}</span></div>
      <div class="eyebrow">{s2_eye}</div>
      <h2 class="slide-h2">{s2_h2}</h2>
      <p class="lead">{s2_lead}</p>

      <div class="card" style="padding:22px 24px;margin-bottom:22px;">
        <div style="display:flex;gap:10px;align-items:stretch;direction:ltr;">
          <div dir="{'rtl' if fa else 'ltr'}" style="flex:4;background:#EDF2F6;border:1px solid rgba(58,90,120,0.28);border-radius:10px;padding:18px 14px;text-align:center;">
            <div style="font-size:21px;font-weight:800;color:var(--steel);">{z1_t}</div>
            <div style="font-size:15px;font-weight:600;color:var(--muted);margin-top:4px;">{z1_s}</div>
          </div>
          <div dir="{'rtl' if fa else 'ltr'}" style="flex:3.2;background:var(--brass-soft);border:2px solid var(--brass);border-radius:10px;padding:18px 14px;text-align:center;">
            <div style="font-size:21px;font-weight:800;color:#7C5816;">{z2_t}</div>
            <div style="font-size:15px;font-weight:700;color:#7C5816;margin-top:4px;">{z2_s}</div>
          </div>
          <div dir="{'rtl' if fa else 'ltr'}" style="flex:4.2;background:var(--slate);border-radius:10px;padding:18px 14px;text-align:center;">
            <div style="font-size:21px;font-weight:800;color:#F5F4F0;">{z3_t}</div>
            <div style="font-size:15px;font-weight:600;color:#D6C49A;margin-top:4px;">{z3_s}</div>
          </div>
        </div>
        <div style="margin-top:14px;height:8px;border-radius:99px;background:linear-gradient(90deg, #3A5A78 0 36%, #A87B28 36% 62%, #15202B 62% 100%);"></div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;font-size:13px;font-weight:700;color:var(--muted);direction:ltr;">
          <span>0 CBM</span><span>10 CBM</span><span style="color:#7C5816;">15 CBM (Maersk guide)</span><span>20 CBM</span><span>28 CBM (20ft usable)</span>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;flex:1;">
        <div class="card" style="border-top:4px solid var(--steel);">
          <div class="badge badge-slate" style="margin-bottom:12px;">LCL</div>
          <div style="font-size:{'22px' if fa else '21px'};font-weight:800;color:var(--slate);margin-bottom:16px;">{lcl_title}</div>
          {pt_list(lcl_pts, "#3A5A78")}
        </div>
        <div class="card" style="border-top:4px solid var(--brass);">
          <div class="badge badge-brass" style="margin-bottom:12px;">FCL</div>
          <div style="font-size:{'22px' if fa else '21px'};font-weight:800;color:var(--slate);margin-bottom:16px;">{fcl_title}</div>
          {pt_list(fcl_pts, "#A87B28")}
        </div>
      </div>

      <div class="footer">
        {signature()}
        <div class="page-num"><span class="swipe">{swipe_txt}</span><span>{s2_num}</span></div>
      </div>
    </div>
    """
    slides.append(wrap(s2, lang))

    # --- SLIDE 3: W/M FORMULA & WORKED EXAMPLES ---
    if fa:
        s3_eye = "۰۳ · فرمول محاسبهٔ کرایه LCL"
        s3_h2 = "هر ۱ متر مکعب = ۱٬۰۰۰ کیلوگرم؛<br>هرکدام بیشتر باشد مبنای فاکتور است"
        s3_lead = "در تعرفهٔ W/M (وزن یا حجم)، بارهای سنگین و کم‌حجم خیلی زودتر از ۱۵ متر مکعب به نقطهٔ سربه‌سر FCL می‌رسند."
        f_lbl = "قانون W/M (Revenue Ton)"
        f_eq = "واحد قابل پرداخت = بیشترین مقدار بین (حجم به CBM) و (وزن به تن)"
        th = ["نمونهٔ بار", "حجم", "وزن ناخالص", "واحد فاکتور (W/M)"]
        rows = [
            ("کارتن‌های سبک", "۴٫۲ CBM", "۹۰۰ کیلوگرم (۰٫۹ تن)", "۴٫۲ W/M", "مبنا: حجم", "steel"),
            ("قطعات صنعتی سنگین", "۱٫۵ CBM", "۲٬۶۰۰ کیلوگرم (۲٫۶ تن)", "۲٫۶ W/M", "مبنا: وزن", "seal"),
            ("دو پالت استاندارد", "۲٫۴ CBM", "۲٬۴۰۰ کیلوگرم (۲٫۴ تن)", "۲٫۴ W/M", "برابر", "slate")
        ]
        warn_t = "دو نکتهٔ مهم در نرخ‌دهی LCL:"
        warn_b = "۱) حداقل کرایه و هزینه‌های محلی معمولاً روی حداقل ۱ W/M بسته می‌شود. ۲) بارهای غیرقابل‌چیدمان روی هم <span class='lat' style='white-space:nowrap;'>(Non-stackable)</span> در بسیاری تعرفه‌ها ضریب ۱٫۵ برابری W/M می‌گیرند."
        s3_num = "۰۳ / ۰۵"
    else:
        s3_eye = "03 · HOW LCL IS BILLED"
        s3_h2 = "1 CBM = 1,000 kg.<br>You pay whichever is higher."
        s3_lead = "Under a Weight or Measure (W/M) tariff, dense cargo hits FCL break-even much earlier than 15 CBM."
        f_lbl = "W/M REVENUE TON RULE"
        f_eq = "Chargeable W/M  =  max( Volume in CBM ,  Gross Weight ÷ 1,000 kg )"
        th = ["Cargo Example", "Volume", "Gross Weight", "Billed Units (W/M)"]
        rows = [
            ("Light cartons", "4.2 CBM", "900 kg (0.9 t)", "4.2 W/M", "Volume wins", "steel"),
            ("Dense machine parts", "1.5 CBM", "2,600 kg (2.6 t)", "2.6 W/M", "Weight wins", "seal"),
            ("Two standard pallets", "2.4 CBM", "2,400 kg (2.4 t)", "2.4 W/M", "Equal", "slate")
        ]
        warn_t = "Two LCL billing surcharges to check upfront:"
        warn_b = "1) Local LCL charges typically enforce a 1 W/M minimum. 2) Non-stackable cargo can trigger a 1.5× multiplier on W/M charges."
        s3_num = "03 / 05"

    rows_html = ""
    for name, vol, wt, wm, note, tone in rows:
        bg_b = "var(--seal-soft)" if tone == "seal" else ("#EDF2F6" if tone == "steel" else "var(--tint)")
        col_b = "var(--seal)" if tone == "seal" else ("var(--steel)" if tone == "steel" else "var(--slate)")
        rows_html += f"""
        <div style="display:grid;grid-template-columns:1.5fr 0.9fr 1.25fr 1.25fr;align-items:center;padding:28px 24px;border-top:1px solid var(--line);font-size:{'19px' if fa else '18px'};">
          <div style="font-weight:700;color:var(--slate);">{name}</div>
          <div style="color:var(--muted);font-weight:600;">{vol}</div>
          <div style="color:var(--muted);font-weight:600;">{wt}</div>
          <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
            <span style="font-weight:800;color:{col_b};font-size:{'21px' if fa else '20px'};">{wm}</span>
            <span style="background:{bg_b};color:{col_b};font-size:13px;font-weight:700;padding:3px 9px;border-radius:5px;">{note}</span>
          </div>
        </div>
        """

    s3 = f"""
    <div class="page">
      <div class="folio"><span class="tag">{folio_l}</span><span>{folio_r}</span></div>
      <div class="eyebrow">{s3_eye}</div>
      <h2 class="slide-h2">{s3_h2}</h2>
      <p class="lead">{s3_lead}</p>

      <div class="card-dark" style="margin-bottom:22px;border-left:5px solid var(--brass);">
        <div style="font-size:14px;font-weight:700;color:#D6C49A;margin-bottom:8px;">{f_lbl}</div>
        <div style="font-size:{'24px' if fa else '24px'};font-weight:800;color:#FFFFFF;line-height:1.4;">{f_eq}</div>
      </div>

      <div class="card" style="padding:0;overflow:hidden;margin-bottom:22px;">
        <div style="display:grid;grid-template-columns:1.5fr 0.9fr 1.25fr 1.25fr;padding:15px 22px;background:var(--tint);font-size:15px;font-weight:700;color:var(--slate);">
          <div>{th[0]}</div><div>{th[1]}</div><div>{th[2]}</div><div>{th[3]}</div>
        </div>
        {rows_html}
      </div>

      <div style="background:var(--seal-soft);border:1px solid rgba(172,62,51,0.28);border-radius:14px;padding:26px 28px;margin-top:8px;">
        <div style="font-size:{'20px' if fa else '19px'};font-weight:800;color:var(--seal);margin-bottom:10px;">{warn_t}</div>
        <div style="font-size:{'18.5px' if fa else '17.5px'};line-height:{'1.62' if fa else '1.48'};color:var(--ink);">{warn_b}</div>
      </div>

      <div class="footer">
        {signature()}
        <div class="page-num"><span class="swipe">{swipe_txt}</span><span>{s3_num}</span></div>
      </div>
    </div>
    """
    slides.append(wrap(s3, lang))

    # --- SLIDE 4: CFS TRAP & BUYER'S CONSOLIDATION ---
    if fa:
        s4_eye = "۰۴ · فراتر از کرایهٔ دریایی"
        s4_h2 = "چرا نرخ ارزان LCL در مقصد<br>می‌تواند گران‌تر از FCL تمام شود؟"
        s4_lead = "بار LCL در دو ایستگاه انبار تجمیع (CFS) تخلیه و بارگیری می‌شود؛ هزینه‌های مقصد و ریسک تأخیر مشترک را از قبل ببینید."
        t1_tag = "مسیر LCL · CFS به CFS"
        t1_steps = ["تحویل به انبار CFS مبدأ و انتظار برای تکمیل کانتینر", "جابه‌جایی بیشتر کنار بار سایر فرستندگان", "تخلیه در CFS مقصد + هزینه‌های محلی (CFS، THC و اسناد)", "ریسک تأخیر اگر بار خریدار دیگری در همان کانتینر بازرسی گمرکی شود"]
        t2_tag = "مسیر FCL · CY به CY"
        t2_steps = ["بارگیری و پلمب یک‌باره در کارخانه یا ترمینال مبدأ", "حمل مستقیم بدون توقف تجمیع و تفکیک", "جابه‌جایی کمتر و ایمنی بالاتر برای بار حساس", "ترخیص مستقل بدون وابستگی به سایر صاحبان کالا"]
        pro_tag = "راهکار حرفه‌ای خریداران چندتأمین‌کننده"
        pro_title = "تجمیع خریدار (Buyer’s Consolidation · CFS / CY)"
        pro_body = "اگر از چند کارخانهٔ مختلف در چین سفارش‌های کوچک دارید، همه را در یک انبار CFS مبدأ داخل یک کانتینر دربست جمع کنید؛ یک بارنامه، یک پلمب و یک ترخیص در مقصد."
        s4_num = "۰۴ / ۰۵"
    else:
        s4_eye = "04 · BEYOND THE OCEAN RATE"
        s4_h2 = "Why a cheap LCL ocean quote<br>can still beat your budget"
        s4_lead = "LCL cargo passes through origin and destination CFS warehouses — adding handling touches, local fees, and shared customs risk."
        t1_tag = "LCL ROUTE · CFS / CFS"
        t1_steps = ["Delivered to origin CFS before LCL cut-off; waits for consolidation", "Extra physical handling alongside other shippers’ cargo", "Stripped at destination CFS: CFS handling, THC & doc fees apply", "A customs exam on another shipper’s goods can hold the whole box"]
        t2_tag = "FCL ROUTE · CY / CY"
        t2_steps = ["Stuffed and sealed once at factory or origin terminal", "Direct terminal-to-terminal routing; no consolidation wait", "Minimal handling touches and lower damage exposure", "Independent customs clearance with zero shared-box risk"]
        pro_tag = "PRO BUYER MOVE · MULTI-SUPPLIER ORDERS"
        pro_title = "Buyer’s Consolidation (CFS / CY)"
        pro_body = "Sourcing smaller lots from several factories in China? Consolidate them at one origin CFS into a single sealed FCL container — one container rate, one seal, one clearance."
        s4_num = "04 / 05"

    def step_list(steps, col):
        return "".join(
            f'<div style="display:flex;gap:11px;align-items:flex-start;margin-bottom:18px;font-size:{"19px" if fa else "18px"};line-height:{"1.62" if fa else "1.48"};color:var(--ink);">'
            f'<span style="font-weight:800;color:{col};flex:none;">•</span><span>{st}</span></div>'
            for st in steps
        )

    s4 = f"""
    <div class="page">
      <div class="folio"><span class="tag">{folio_l}</span><span>{folio_r}</span></div>
      <div class="eyebrow">{s4_eye}</div>
      <h2 class="slide-h2">{s4_h2}</h2>
      <p class="lead">{s4_lead}</p>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:20px;">
        <div class="card" style="border-top:4px solid var(--seal);">
          <div class="badge badge-seal" style="margin-bottom:14px;">{t1_tag}</div>
          {step_list(t1_steps, "var(--seal)")}
        </div>
        <div class="card" style="border-top:4px solid var(--slate);">
          <div class="badge badge-slate" style="margin-bottom:14px;">{t2_tag}</div>
          {step_list(t2_steps, "var(--slate)")}
        </div>
      </div>

      <div class="card-dark" style="border-top:4px solid var(--brass);padding:32px 30px;margin-top:8px;">
        <div style="font-size:14px;font-weight:700;color:#D6C49A;margin-bottom:8px;">{pro_tag}</div>
        <div style="font-size:{'24px' if fa else '23px'};font-weight:800;color:#FFFFFF;margin-bottom:10px;">{pro_title}</div>
        <div style="font-size:{'18.5px' if fa else '17.5px'};line-height:{'1.62' if fa else '1.48'};color:rgba(245,244,240,0.88);">{pro_body}</div>
      </div>

      <div class="footer">
        {signature()}
        <div class="page-num"><span class="swipe">{swipe_txt}</span><span>{s4_num}</span></div>
      </div>
    </div>
    """
    slides.append(wrap(s4, lang))

    # --- SLIDE 5: CHECKLIST + CTA ---
    if fa:
        s5_eye = "۰۵ · چک‌لیست قبل از رزرو"
        s5_h2 = "۴ بررسی کلیدی پیش از انتخاب<br>LCL یا FCL از چین"
        checks = [
            ("۰۱", "حجم (CBM) و وزن ناخالص (تن) را هم‌زمان بسنجید", "تا واحد واقعی W/M را پیش از استعلام بدانید؛ بار سنگین زودتر به FCL می‌رسد."),
            ("۰۲", "در بازهٔ ۱۲ تا ۱۸ CBM هر دو قیمت را بگیرید", "مجموع هزینهٔ درِ کارخانه تا مقصد (Door-to-Door) را برای LCL و کانتینر ۲۰ فوت مقایسه کنید."),
            ("۰۳", "ریزهزینه‌های CFS مقصد را کتبی بخواهید", "هرگز فقط نرخ پایهٔ دریایی LCL را با کرایهٔ FCL مقایسه نکنید."),
            ("۰۴", "خرید از چند کارخانه؟ گزینهٔ CFS / CY را بررسی کنید", "تجمیع سفارش‌ها در مبدأ چین، هزینهٔ چند LCL جداگانه و ریسک آسیب را کم می‌کند.")
        ]
        cta_h = "برای مقایسهٔ دقیق LCL و FCL بارتان از چین راهنمایی می‌خواهید؟"
        cta_b = "این پست را ذخیره کنید، برای همکارتان بفرستید یا حجم و وزن بارتان را در دایرکت ارسال کنید."
        src = "منابع: راهنمای رسمی Maersk (مه ۲۰۲۵)، سوالات متداول LCL مرسک، راهنمای Dockflow / DCSA (دسامبر ۲۰۲۶) · عکس: Hummelhummel (CC BY-SA 4.0)"
        s5_num = "۰۵ / ۰۵"
    else:
        s5_eye = "05 · BEFORE YOU BOOK"
        s5_h2 = "4 checks before locking<br>LCL or FCL from China"
        checks = [
            ("01", "Calculate both CBM and gross weight (tonnes)", "Find your real chargeable W/M upfront — dense cargo reaches FCL break-even early."),
            ("02", "Get dual quotes between 12 and 18 CBM", "Compare full door-to-door totals for LCL vs. a 20ft FCL container, not ocean freight alone."),
            ("03", "Request itemized destination CFS fees in writing", "Ask for CFS handling, THC, doc fees, and any non-stackable multiplier before booking."),
            ("04", "Buying from multiple factories? Use CFS / CY", "Consolidate separate China orders into one sealed FCL container to cut cost and handling.")
        ]
        cta_h = "Need a side-by-side LCL vs. FCL quote from China?"
        cta_b = "Save this guide for your next order, share it with your team, or DM us your CBM & gross weight."
        src = "Sources: Maersk FCL vs LCL Guide (May 2025), Maersk LCL FAQs, Dockflow / DCSA Guide (Dec 2026) · Photo: Hummelhummel (CC BY-SA 4.0)"
        s5_num = "05 / 05"

    checks_html = "".join(
        f'<div class="card" style="display:flex;gap:18px;align-items:flex-start;padding:24px 24px;margin-bottom:16px;">'
        f'<div style="width:42px;height:42px;border-radius:10px;background:var(--slate);color:#D6C49A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;flex:none;">{n}</div>'
        f'<div><div style="font-size:{"20px" if fa else "19px"};font-weight:800;color:var(--slate);margin-bottom:4px;">{t}</div>'
        f'<div style="font-size:{"17.5px" if fa else "16.5px"};line-height:{"1.52" if fa else "1.42"};color:var(--muted);">{d}</div></div></div>'
        for n, t, d in checks
    )

    s5 = f"""
    <div class="page">
      <div class="folio"><span class="tag">{folio_l}</span><span>{folio_r}</span></div>
      <div class="eyebrow">{s5_eye}</div>
      <h2 class="slide-h2" style="margin-bottom:18px;">{s5_h2}</h2>

      <div style="margin-bottom:14px;">{checks_html}</div>

      <div class="card-dark" style="padding:28px 30px;border-left:5px solid var(--brass);margin-top:8px;margin-bottom:16px;">
        <div style="font-size:{'21px' if fa else '20px'};font-weight:800;color:#FFFFFF;margin-bottom:6px;">{cta_h}</div>
        <div style="font-size:{'17.5px' if fa else '16.5px'};line-height:1.5;color:rgba(245,244,240,0.86);margin-bottom:8px;">{cta_b}</div>
        <div class="lat" style="font-size:18px;font-weight:800;color:#D6C49A;">linkwinco.com</div>
      </div>

      <div style="font-size:12.5px;line-height:1.45;color:var(--muted);margin-bottom:6px;">{src}</div>

      <div class="footer" style="padding-top:14px;">
        {signature()}
        <div class="page-num"><span>{s5_num}</span></div>
      </div>
    </div>
    """
    slides.append(wrap(s5, lang))
    return slides


# ==============================================================================
# WECHAT MOMENTS SINGLE-IMAGE ENGLISH CARD (1080 x 1440 PNG)
# ==============================================================================
def build_wechat_card():
    body = f"""
    <div class="page" style="padding:44px 52px 36px;">
      {echo("right", bottom="-120px", inset="-95px")}
      <div class="folio" style="padding-bottom:14px;">
        <span class="tag">LINKWIN TRADING · CHINA OCEAN FREIGHT BRIEF</span>
        <span>28 DEC 2026</span>
      </div>

      <div style="display:grid;grid-template-columns:1.25fr 0.95fr;gap:22px;align-items:center;margin-top:20px;margin-bottom:20px;">
        <div>
          <div style="font-size:14px;font-weight:700;color:var(--brass);letter-spacing:0.13em;margin-bottom:8px;">LCL VS. FCL DECISION SHEET</div>
          <h1 style="font-size:44px;line-height:1.06;margin-bottom:12px;">When sharing a container costs more</h1>
          <p style="font-size:18px;line-height:1.45;color:var(--muted);">Break-even CBM, W/M billing math, destination CFS fees & Buyer’s Consolidation — one-page buyer reference.</p>
        </div>
        <div style="height:245px;border-radius:14px;overflow:hidden;border:1px solid var(--line-strong);">
          <img src="{PHOTO_REL_SINGLE}" style="width:100%;height:100%;object-fit:cover;object-position:50% 48%;">
        </div>
      </div>

      <!-- Break-even bar -->
      <div class="card" style="padding:22px 24px;margin-bottom:20px;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <span style="font-size:14px;font-weight:800;color:var(--slate);letter-spacing:0.08em;">1 · VOLUME BREAK-EVEN ZONE (MAERSK GUIDE)</span>
          <span style="font-size:13px;font-weight:700;color:var(--muted);">LCL max: 60 CBM / 20,000 kg</span>
        </div>
        <div style="display:flex;gap:10px;">
          <div style="flex:3.8;background:#EDF2F6;border:1px solid rgba(58,90,120,0.25);border-radius:9px;padding:12px;text-align:center;">
            <div style="font-size:19px;font-weight:800;color:var(--steel);">0–12 CBM</div>
            <div style="font-size:13.5px;color:var(--muted);font-weight:600;">LCL (2–3 pallets)</div>
          </div>
          <div style="flex:3.4;background:var(--brass-soft);border:2px solid var(--brass);border-radius:9px;padding:12px;text-align:center;">
            <div style="font-size:19px;font-weight:800;color:#7C5816;">12–18 CBM</div>
            <div style="font-size:13.5px;color:#7C5816;font-weight:700;">Dual-quote both</div>
          </div>
          <div style="flex:4;background:var(--slate);border-radius:9px;padding:12px;text-align:center;">
            <div style="font-size:19px;font-weight:800;color:#FFFFFF;">15–20+ CBM</div>
            <div style="font-size:13.5px;color:#D6C49A;font-weight:600;">20ft FCL flat rate</div>
          </div>
        </div>
      </div>

      <!-- W/M table -->
      <div class="card" style="padding:22px 24px;margin-bottom:20px;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <span style="font-size:14px;font-weight:800;color:var(--slate);letter-spacing:0.08em;">2 · LCL W/M BILLING: 1 CBM = 1,000 KG (HIGHER APPLIES)</span>
          <span style="font-size:13px;font-weight:700;color:var(--seal);">Min 1 W/M · Non-stackable: 1.5×</span>
        </div>
        <div style="display:grid;grid-template-columns:1.4fr 0.85fr 1.15fr 1.25fr;font-size:13.5px;font-weight:700;color:var(--muted);padding:8px 12px;background:var(--tint);border-radius:7px;margin-bottom:6px;">
          <div>Cargo Example</div><div>Volume</div><div>Gross Weight</div><div>Billed W/M</div>
        </div>
        <div style="display:grid;grid-template-columns:1.4fr 0.85fr 1.15fr 1.25fr;font-size:15.5px;padding:13px 14px;border-bottom:1px solid var(--line);align-items:center;">
          <div style="font-weight:700;">Light cartons</div><div>4.2 CBM</div><div>900 kg (0.9 t)</div><div style="font-weight:800;color:var(--steel);">4.2 W/M (Volume)</div>
        </div>
        <div style="display:grid;grid-template-columns:1.4fr 0.85fr 1.15fr 1.25fr;font-size:15.5px;padding:13px 14px;border-bottom:1px solid var(--line);align-items:center;">
          <div style="font-weight:700;">Dense machine parts</div><div>1.5 CBM</div><div>2,600 kg (2.6 t)</div><div style="font-weight:800;color:var(--seal);">2.6 W/M (Weight)</div>
        </div>
        <div style="display:grid;grid-template-columns:1.4fr 0.85fr 1.15fr 1.25fr;font-size:15.5px;padding:13px 14px;align-items:center;">
          <div style="font-weight:700;">Two standard pallets</div><div>2.4 CBM</div><div>2,400 kg (2.4 t)</div><div style="font-weight:800;color:var(--slate);">2.4 W/M (Equal)</div>
        </div>
      </div>

      <!-- CFS vs CY + Pro Move -->
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:20px;flex:1;">
        <div class="card" style="padding:18px 20px;border-top:4px solid var(--seal);">
          <div style="font-size:13.5px;font-weight:800;color:var(--seal);letter-spacing:0.08em;margin-bottom:8px;">3 · LCL HIDDEN COST & RISK (CFS/CFS)</div>
          <div style="font-size:17px;line-height:1.58;color:var(--ink);">
            • Origin CFS cut-off & consolidation wait<br>
            • Extra handling touches beside other shippers’ goods<br>
            • Destination CFS stripping, THC & doc fees per B/L<br>
            • Shared-box risk: another shipper’s exam can delay yours
          </div>
        </div>
        <div class="card" style="padding:18px 20px;border-top:4px solid var(--brass);">
          <div style="font-size:13.5px;font-weight:800;color:#7C5816;letter-spacing:0.08em;margin-bottom:8px;">4 · FCL & BUYER’S CONSOLIDATION</div>
          <div style="font-size:17px;line-height:1.58;color:var(--ink);">
            • <b>FCL (CY/CY):</b> Sealed origin-to-destination, direct transit, independent customs clearance.<br>
            • <b>Multi-factory China orders?</b> Use <b>CFS / CY</b>: merge small lots at one China CFS into one sealed FCL box.
          </div>
        </div>
      </div>

      <!-- Buyer rule bar -->
      <div class="card-dark" style="padding:22px 26px;display:flex;justify-content:space-between;align-items:center;border-left:5px solid var(--brass);margin-bottom:14px;">
        <div>
          <div style="font-size:13px;font-weight:700;color:#D6C49A;letter-spacing:0.08em;margin-bottom:3px;">BUYER RULE BEFORE BOOKING</div>
          <div style="font-size:16.5px;font-weight:700;color:#FFFFFF;">Compare total door-to-door quotes (incl. destination CFS fees) — never ocean freight alone.</div>
        </div>
        <div style="font-size:18px;font-weight:800;color:#D6C49A;flex:none;margin-left:18px;">linkwinco.com</div>
      </div>

      <div style="font-size:12px;color:var(--muted);margin-bottom:8px;">
        Sources: Maersk FCL vs LCL Guide (May 2025), Maersk LCL FAQs, Dockflow / DCSA Guide (Dec 2026) · Photo: Hummelhummel (CC BY-SA 4.0)
      </div>

      <div class="footer" style="padding-top:12px;">
        {signature()}
        <div style="font-size:14px;font-weight:700;color:var(--muted);letter-spacing:0.08em;">CHINA SOURCING & OCEAN LOGISTICS</div>
      </div>
    </div>
    """
    return wrap(body, "en", w=1080, h=1440, rel="../../..")


# ==============================================================================
# X (TWITTER) 16:9 LANDSCAPE SINGLE-IMAGE ENGLISH CARD (1600 x 900 PNG)
# ==============================================================================
def build_x_card():
    body = f"""
    <div class="page" style="padding:34px 48px 28px;">
      {echo("right", bottom="-130px", inset="-90px")}
      <div class="folio" style="padding-bottom:12px;font-size:14px;">
        <span class="tag">LINKWIN TRADING · CHINA OCEAN FREIGHT BRIEF</span>
        <span>28 DEC 2026 · LCL VS. FCL REFERENCE</span>
      </div>

      <!-- Header row -->
      <div style="display:grid;grid-template-columns:1.55fr 0.85fr;gap:28px;align-items:center;margin-top:16px;margin-bottom:18px;">
        <div>
          <h1 style="font-size:38px;line-height:1.08;margin-bottom:10px;">LCL or FCL? When sharing a container costs more</h1>
          <p style="font-size:17.5px;line-height:1.42;color:var(--muted);">Break-even CBM, W/M revenue-ton billing, destination CFS charges & Buyer’s Consolidation (CFS/CY) — verified from Maersk & DCSA.</p>
        </div>
        <div style="height:142px;border-radius:12px;overflow:hidden;border:1px solid var(--line-strong);">
          <img src="{PHOTO_REL_SINGLE}" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%;">
        </div>
      </div>

      <!-- 3-column executive grid -->
      <div style="display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:18px;flex:1;margin-bottom:14px;">
        <!-- Col 1: Break-even -->
        <div class="card" style="padding:20px 22px;border-top:4px solid var(--steel);display:flex;flex-direction:column;">
          <div style="font-size:13px;font-weight:800;color:var(--steel);letter-spacing:0.1em;margin-bottom:10px;">01 · BREAK-EVEN ZONE</div>
          <div style="display:flex;flex-direction:column;gap:9px;margin-bottom:14px;">
            <div style="background:#EDF2F6;border-radius:8px;padding:18px 18px;display:flex;justify-content:space-between;align-items:center;">
              <span style="font-weight:800;color:var(--steel);font-size:17px;">0–12 CBM</span>
              <span style="font-size:13.5px;color:var(--muted);font-weight:600;">LCL (2–3 pallets)</span>
            </div>
            <div style="background:var(--brass-soft);border:2px solid var(--brass);border-radius:8px;padding:18px 18px;display:flex;justify-content:space-between;align-items:center;">
              <span style="font-weight:800;color:#7C5816;font-size:17px;">12–18 CBM</span>
              <span style="font-size:13.5px;color:#7C5816;font-weight:700;">Dual-quote both</span>
            </div>
            <div style="background:var(--slate);border-radius:8px;padding:18px 18px;display:flex;justify-content:space-between;align-items:center;">
              <span style="font-weight:800;color:#FFFFFF;font-size:17px;">15–20+ CBM</span>
              <span style="font-size:13.5px;color:#D6C49A;font-weight:600;">20ft FCL wins</span>
            </div>
          </div>
          <div style="font-size:16px;line-height:1.58;color:var(--muted);margin-top:auto;padding-top:14px;border-top:1px solid var(--line);">
            Even partially full, flat-rate FCL often beats per-CBM freight + LCL local fees. Maersk LCL cap: 60 CBM / 20,000 kg.
          </div>
        </div>

        <!-- Col 2: W/M Formula -->
        <div class="card" style="padding:20px 22px;border-top:4px solid var(--brass);display:flex;flex-direction:column;">
          <div style="font-size:13px;font-weight:800;color:#7C5816;letter-spacing:0.1em;margin-bottom:10px;">02 · LCL W/M RULE: 1 CBM = 1,000 KG</div>
          <div style="background:var(--slate);color:#FFFFFF;border-radius:8px;padding:10px 14px;font-size:15px;font-weight:700;margin-bottom:12px;">
            Chargeable W/M = max( CBM , Weight in tonnes )
          </div>
          <div style="font-size:16.5px;display:flex;flex-direction:column;gap:18px;margin-top:10px;margin-bottom:16px;">
            <div style="display:flex;justify-content:space-between;padding-bottom:7px;border-bottom:1px solid var(--line);">
              <span><b>Light cartons</b> · 4.2 CBM / 900 kg</span>
              <span style="font-weight:800;color:var(--steel);">4.2 W/M</span>
            </div>
            <div style="display:flex;justify-content:space-between;padding-bottom:7px;border-bottom:1px solid var(--line);">
              <span><b>Machine parts</b> · 1.5 CBM / 2,600 kg</span>
              <span style="font-weight:800;color:var(--seal);">2.6 W/M</span>
            </div>
            <div style="display:flex;justify-content:space-between;padding-bottom:4px;">
              <span><b>Two pallets</b> · 2.4 CBM / 2,400 kg</span>
              <span style="font-weight:800;color:var(--slate);">2.4 W/M</span>
            </div>
          </div>
          <div style="background:var(--seal-soft);border-radius:10px;padding:16px 18px;font-size:15px;line-height:1.48;color:var(--seal);font-weight:700;margin-top:auto;">
            Dense cargo hits FCL break-even earlier. Check 1 W/M minimum &amp; 1.5× non-stackable multiplier.
          </div>
        </div>

        <!-- Col 3: CFS vs CY + Pro Move -->
        <div class="card" style="padding:20px 22px;border-top:4px solid var(--seal);display:flex;flex-direction:column;">
          <div style="font-size:13px;font-weight:800;color:var(--seal);letter-spacing:0.1em;margin-bottom:10px;">03 · CFS TRAP &amp; BUYER’S MOVE</div>
          <div style="font-size:16.5px;line-height:1.72;color:var(--ink);margin-top:4px;margin-bottom:16px;">
            • <b>LCL (CFS/CFS):</b> Origin consolidation wait, destination CFS stripping + THC/doc fees, extra handling &amp; shared customs exam risk.<br>
            • <b>FCL (CY/CY):</b> Sealed origin-to-destination, direct routing, single clearance.
          </div>
          <div style="background:var(--slate);color:#F5F4F0;border-left:4px solid var(--brass);border-radius:10px;padding:18px 20px;margin-top:auto;">
            <div style="font-size:12px;font-weight:700;color:#D6C49A;letter-spacing:0.08em;margin-bottom:4px;">MULTI-FACTORY CHINA ORDERS</div>
            <div style="font-size:15.5px;line-height:1.5;">Use <b>Buyer’s Consolidation (CFS/CY)</b>: merge small lots from multiple Chinese factories at one origin CFS into one sealed FCL container.</div>
          </div>
        </div>
      </div>

      <!-- Bottom footer -->
      <div class="footer" style="padding-top:12px;">
        {signature()}
        <div style="font-size:12.5px;color:var(--muted);text-align:center;">
          Sources: Maersk FCL vs LCL Guide (May 2025), Maersk LCL FAQs, Dockflow / DCSA (Dec 2026) · Photo: Hummelhummel (CC BY-SA 4.0)
        </div>
        <div style="font-size:18px;font-weight:800;color:var(--slate);">linkwinco.com</div>
      </div>
    </div>
    """
    return wrap(body, "en", w=1600, h=900, rel="../../..")


def render_all():
    jobs = []
    # FA & EN carousels
    for lang in ("fa", "en"):
        slides = build_carousel_slides(lang)
        out_dir = os.path.join(BASE, lang, "carousel")
        os.makedirs(out_dir, exist_ok=True)
        for idx, html in enumerate(slides, 1):
            html_path = os.path.join(out_dir, f"slide-{idx}.html")
            jpg_path = os.path.join(out_dir, f"2026-12-28-lcl-vs-fcl-{lang}-{idx}.jpg")
            open(html_path, "w", encoding="utf-8").write(html)
            jobs.append((html_path, jpg_path, 1080, 1350, "JPEG"))

    # WeChat Moments card
    wc_dir = os.path.join(BASE, "wechat")
    os.makedirs(wc_dir, exist_ok=True)
    wc_html = os.path.join(wc_dir, "wechat-moments-en.html")
    wc_png = os.path.join(wc_dir, "wechat-moments-en.png")
    open(wc_html, "w", encoding="utf-8").write(build_wechat_card())
    jobs.append((wc_html, wc_png, 1080, 1440, "PNG"))

    # X 16:9 card
    x_dir = os.path.join(BASE, "x")
    os.makedirs(x_dir, exist_ok=True)
    x_html = os.path.join(x_dir, "x-post-en.html")
    x_png = os.path.join(x_dir, "x-post-en.png")
    open(x_html, "w", encoding="utf-8").write(build_x_card())
    jobs.append((x_html, x_png, 1600, 900, "PNG"))

    # Write WeChat Moments English caption
    wc_caption = (
        "LCL or FCL from China? Sharing a container is not always cheaper.\n"
        "Under ~15 CBM usually favors LCL, but between 12 and 18 CBM—or with dense cargo billed on W/M (1 CBM = 1,000 kg, higher applies)—a 20ft FCL container can cost less once destination CFS fees are included.\n"
        "Always compare total door-to-door quotes, not ocean freight alone.\n"
        "linkwinco.com"
    )
    open(os.path.join(wc_dir, "caption-en.txt"), "w", encoding="utf-8").write(wc_caption + "\n")

    any_err = False
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--font-render-hinting=none", "--force-color-profile=srgb"])
        for html_path, out_path, w, h, fmt in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.goto("file://" + os.path.abspath(html_path), wait_until="networkidle")
            page.evaluate("document.fonts.ready.then(() => true)")
            page.evaluate("Promise.all([...document.fonts].filter(f=>f.status==='unloaded').map(f=>f.load().catch(()=>null)))")
            page.wait_for_timeout(350)
            res = page.evaluate(CHECK_JS)
            png_bytes = page.screenshot(type="png", full_page=False)
            page.close()
            im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
            if fmt == "JPEG":
                im.save(out_path, "JPEG", quality=93, subsampling=0, optimize=True)
            else:
                im.save(out_path, "PNG", optimize=True)
            probs = res["bad"] + [f"font:{f}" for f in res["fonts"]] + [f"img:{i}" for i in res["imgs"]]
            status = "OK" if not probs else f"ERR({len(probs)}): " + "; ".join(probs)
            if probs:
                any_err = True
            print(f"{os.path.relpath(out_path, BASE)}  {w}x{h}  {os.path.getsize(out_path)//1024} KB  {status}")
        browser.close()
    if any_err:
        sys.exit(2)

if __name__ == "__main__":
    render_all()
