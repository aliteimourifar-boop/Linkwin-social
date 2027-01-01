#!/usr/bin/env python3
"""2027-01-01 — Incoterms 2020: EXW vs. FOB vs. CIF for China Importers.
Art direction: Royal Indigo & Burnished Copper on Crisp Porcelain (Maritime Trade Monograph).
Generates:
  - fa/slide-01..05.png (1080x1350, Persian RTL, Vazirmatn)
  - en/slide-01..05.png (1080x1350, English LTR, Sora + Figtree + IBM Plex Mono)
  - wechat/wechat-moments-en.png (1080x1440, English standalone infographic)
  - x/x-post-en.png (1600x900, English 16:9 landscape for Linky X)
"""
import os, sys
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

BASE = os.path.join(ROOT, "posts/2027-01-01")
FONT_FA = os.path.join(ROOT, "posts/2026-12-31/assets")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

PHOTO_PORT = f"file://{BASE}/assets/hero-port-30979.jpg"
PHOTO_WH   = f"file://{BASE}/assets/hero-warehouse-23550.jpg"
PHOTO_SHIP = f"file://{BASE}/assets/qc-clip3-35869.jpg"

def base_css(lang, w, h):
    fa = (lang == "fa")
    fonts = ""
    for wt, name in [(400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold")]:
        fonts += f"@font-face{{font-family:'Vazirmatn';src:url('file://{FONT_FA}/Vazirmatn-{name}.ttf');font-weight:{wt};}}\n"
    fonts += f"""
    @font-face{{font-family:'Sora';src:url('file://{ROOT}/fonts/sora/Sora-VariableFont_wght.ttf');font-weight:100 900;}}
    @font-face{{font-family:'Figtree';src:url('file://{ROOT}/fonts/figtree/Figtree-Variable.ttf');font-weight:100 900;}}
    @font-face{{font-family:'IBMPlexMono';src:url('file://{ROOT}/fonts/lib/ibm-plex-mono-latin-500-normal.woff2');font-weight:500;}}
    """
    return fonts + MARK_CSS + f"""
    :root {{
      --porcelain: #F5F7FB;
      --white: #FFFFFF;
      --indigo: #141E46;
      --indigo-deep: #0D1533;
      --indigo-mid: #1E2D66;
      --ink: #141E46;
      --muted: #475569;
      --line: #D8E0EE;
      --copper: #C2591A;
      --copper-bright: #E07A3A;
      --copper-soft: #FFF1E6;
      --cobalt: #1D4ED8;
      --cobalt-soft: #DBEAFE;
      --slate-soft: #E8EEF8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: {w}px; height: {h}px; overflow: hidden;
      background: var(--porcelain); color: var(--ink);
      font-family: {'"Vazirmatn", sans-serif' if fa else '"Figtree", sans-serif'};
      direction: {'rtl' if fa else 'ltr'};
      -webkit-font-smoothing: antialiased;
    }}
    .display {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"Sora", sans-serif'};
      letter-spacing: {'0' if fa else '-0.025em'};
    }}
    .mono {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"IBMPlexMono", monospace'};
      letter-spacing: 0;
      font-variant-numeric: tabular-nums;
    }}
    .canvas {{
      width: {w}px; height: {h}px; position: relative; overflow: hidden;
      display: flex; flex-direction: column;
    }}
    .pad {{ padding: 48px 56px 40px 56px; }}
    .topbar {{
      display: flex; align-items: center; justify-content: space-between;
      padding-bottom: 18px; border-bottom: 2px solid var(--line);
      margin-bottom: 26px;
    }}
    .pill {{
      display: inline-flex; align-items: center; gap: 8px;
      padding: 7px 16px; border-radius: 999px;
      font-size: {'16px' if fa else '15px'}; font-weight: 700;
    }}
    .pill-indigo {{ background: var(--indigo); color: #FFFFFF; }}
    .pill-copper {{ background: var(--copper-soft); color: var(--copper); border: 1.5px solid #F4C4A2; }}
    .pill-cobalt {{ background: var(--cobalt-soft); color: var(--cobalt); border: 1.5px solid #BFDBFE; }}
    .slide-idx {{
      font-size: 16px; font-weight: 700; color: var(--muted);
    }}
    .footer {{
      margin-top: auto; padding-top: 18px;
      border-top: 1.5px solid var(--line);
      display: flex; align-items: center; justify-content: space-between;
    }}
    .footer-dark {{
      margin-top: auto; padding-top: 18px;
      border-top: 1.5px solid rgba(255,255,255,0.16);
      display: flex; align-items: center; justify-content: space-between;
    }}
    .lw-light {{ --lw-sig-h: 44px; --lw-seal: #C2591A; --lw-ink: #141E46; }}
    .lw-dark  {{ --lw-sig-h: 44px; --lw-seal: #E07A3A; --lw-ink: rgba(255,255,255,0.92); }}
    .url-tag {{
      font-size: 18px; font-weight: 700; color: var(--muted); direction: ltr;
    }}
    .url-tag-dark {{
      font-size: 18px; font-weight: 700; color: #FDBA74; direction: ltr;
    }}
    """

def wrap_html(lang, w, h, body_html, extra_css=""):
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='fa' else 'ltr'}">
<head><meta charset="utf-8"><style>{base_css(lang, w, h)}{extra_css}</style></head>
<body>{body_html}</body></html>"""

# ---------------- SLIDE 1 (HERO SPLIT) ----------------
def slide1(lang):
    fa = (lang == "fa")
    eyebrow = "راهنمای مرجع اینکوترمز ۲۰۲۰ · ۱۱ دی ۱۴۰۵" if fa else "ICC INCOTERMS® 2020 · Q1 2027 BUYER MONOGRAPH"
    badge = "صفحه ۱ از ۵" if fa else "01 / 05"
    h1 = (
        "چرا پیش‌فاکتور ارزان‌تر <span class='acc'>CIF</span><br>در بندر مقصد گران‌تر تمام می‌شود؟"
        if fa else
        "Why a ‘Cheaper’ <span class='acc'>CIF</span> Quote<br>Often Costs More at Port."
    )
    sub = (
        "مقایسهٔ دقیق EXW، FOB و CIF بر اساس قواعد رسمی اتاق بازرگانی بین‌المللی (ICC) — پیش از امضای سفارش‌های فصل اول ۲۰۲۷."
        if fa else
        "EXW vs. FOB vs. CIF compared under official ICC rules — where China importers actually lose margin before signing Q1 orders."
    )
    chips = (
        [("EXW", "گمرک صادراتی با خریدار"), ("FOB", "کنترل کرایه و مقصد با شما"), ("CIF", "تلهٔ هزینه‌های DTHC و CISF")]
        if fa else
        [("EXW", "Buyer clears China export"), ("FOB", "You control freight & fees"), ("CIF", "Watch DTHC & CISF traps")]
    )
    chips_html = "".join(
        f"<div class='chip'><span class='chip-k mono'>{k}</span><span class='chip-v'>{v}</span></div>"
        for k, v in chips
    )
    extra = f"""
    .hero-top {{
      height: 635px; position: relative; overflow: hidden;
      background: #0D1533;
    }}
    .hero-top img {{
      width: 100%; height: 100%; object-fit: cover; object-position: center 45%;
      filter: contrast(1.06) saturate(0.95);
    }}
    .hero-scrim {{
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(13,21,51,0.58) 0%, rgba(13,21,51,0.18) 48%, rgba(20,30,70,0.98) 100%);
    }}
    .hero-bar {{
      position: absolute; top: 38px; left: 56px; right: 56px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .hero-pill {{
      background: rgba(194,89,26,0.94); color: #FFFFFF;
      padding: 9px 20px; border-radius: 999px;
      font-size: {'16px' if fa else '14px'}; font-weight: 800;
      letter-spacing: {'0' if fa else '0.04em'};
    }}
    .hero-idx {{
      background: rgba(13,21,51,0.72); color: #E2E8F0;
      border: 1px solid rgba(255,255,255,0.22);
      padding: 8px 16px; border-radius: 999px; font-size: 15px; font-weight: 700;
    }}
    .hero-bot {{
      flex: 1; background: var(--indigo); color: #FFFFFF;
      padding: 34px 56px 40px 56px;
      display: flex; flex-direction: column; position: relative;
    }}
    .hero-h1 {{
      font-size: {'52px' if fa else '50px'}; font-weight: 800;
      line-height: {'1.30' if fa else '1.14'}; color: #FFFFFF;
      margin-bottom: 20px;
    }}
    .hero-h1 .acc {{ color: #FDBA74; }}
    .hero-sub {{
      font-size: {'23px' if fa else '22px'}; font-weight: 500;
      line-height: {'1.62' if fa else '1.46'}; color: #CBD5E1;
      margin-bottom: 30px; max-width: 920px;
    }}
    .chips {{
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px;
      margin-bottom: 26px;
    }}
    .chip {{
      background: rgba(255,255,255,0.07);
      border: 1.5px solid rgba(255,255,255,0.16);
      border-top: 4px solid #E07A3A;
      border-radius: 14px; padding: 20px 20px;
      display: flex; flex-direction: column; gap: 6px;
    }}
    .chip-k {{ font-size: 22px; font-weight: 800; color: #FDBA74; direction: ltr; text-align: {'right' if fa else 'left'}; }}
    .chip-v {{ font-size: {'17px' if fa else '16px'}; font-weight: 600; color: #F1F5F9; line-height: 1.38; }}
    """
    body = f"""
    <div class="canvas">
      <div class="hero-top">
        <img src="{PHOTO_PORT}" alt="Container port">
        <div class="hero-scrim"></div>
        <div class="hero-bar">
          <div class="hero-pill">{eyebrow}</div>
          <div class="hero-idx mono">{badge}</div>
        </div>
      </div>
      <div class="hero-bot">
        <div class="display hero-h1">{h1}</div>
        <div class="hero-sub">{sub}</div>
        <div class="chips">{chips_html}</div>
        <div class="footer-dark">
          <div class="lw-dark">{signature()}</div>
          <div class="url-tag-dark mono">linkwinco.com</div>
        </div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

# ---------------- SLIDE 2 (COMPARISON MATRIX) ----------------
def slide2(lang):
    fa = (lang == "fa")
    eyebrow = "ماتریس رسمی ICC · مقایسهٔ ۳ قاعده" if fa else "OFFICIAL ICC MATRIX · SIDE-BY-SIDE"
    idx = "صفحه ۲ از ۵" if fa else "02 / 05"
    title = (
        "در هر قاعده، چه کسی مسئول ریسک و هزینه است؟"
        if fa else
        "Who Carries Risk & Cost Under Each Rule?"
    )
    if fa:
        cols = ["مرحلهٔ حمل و گمرک", "EXW · درب کارخانه", "FOB · روی کشتی ✓", "CIF · تا بندر مقصد"]
        rows = [
            ("نقطهٔ تحویل کالا", "انبار یا کارخانهٔ فروشنده", "روی عرشهٔ کشتی در بندر چین", "روی عرشهٔ کشتی در بندر چین"),
            ("نقطهٔ انتقال ریسک", "درب کارخانه (پیش از بارگیری)", "روی عرشه در بندر مبدا چین", "روی عرشه در بندر مبدا چین!"),
            ("گمرک صادراتی چین", "خریدار (ریسک نبود مجوز)", "فروشنده", "فروشنده"),
            ("کرایهٔ دریایی و بیمه", "خریدار (انتخاب آزاد)", "خریدار (شفاف و قابل کنترل)", "فروشنده (بیمه فقط کلوز C)"),
            ("هزینه‌های بندر مقصد", "خریدار (مشخص از ابتدا)", "خریدار (مشخص از ابتدا)", "خریدار (ریسک DTHC / CISF)")
        ]
        note = "نکتهٔ کلیدی ICC: برای بار کانتینری که در ترمینال (CY) تحویل می‌شود، قاعدهٔ FCA از نظر فنی دقیق‌تر از FOB و جایگزین امن‌تر EXW است."
    else:
        cols = ["Stage / Obligation", "EXW · Factory", "FOB · On Board ✓", "CIF · Dest. Port"]
        rows = [
            ("Delivery Point", "Seller’s factory / warehouse", "On board vessel, China port", "On board vessel, China port"),
            ("Risk Transfers", "At factory gate (pre-loading)", "On board at Chinese port", "On board at Chinese port!"),
            ("China Export Customs", "Buyer (license risk)", "Seller", "Seller"),
            ("Ocean Freight & Ins.", "Buyer (full control)", "Buyer (transparent rates)", "Seller (min. Clause C only)"),
            ("Destination Charges", "Buyer (known upfront)", "Buyer (known upfront)", "Buyer (DTHC / CISF risk)")
        ]
        note = "ICC Note: For containerized cargo handed over at a terminal (CY) before vessel loading, FCA is technically more precise than FOB — and ICC’s safer alternative to EXW."

    th_html = "".join(
        f"<th class='{'th-fob' if i==2 else ('th-cif' if i==3 else '')}'>{c}</th>"
        for i, c in enumerate(cols)
    )
    tr_html = ""
    for r in rows:
        tr_html += "<tr>" + "".join(
            f"<td class='{'td-k' if i==0 else ('td-fob' if i==2 else ('td-cif' if i==3 else ''))}'>{cell}</td>"
            for i, cell in enumerate(r)
        ) + "</tr>"

    extra = f"""
    .h2 {{ font-size: {'40px' if fa else '38px'}; font-weight: 800; line-height: 1.24; color: var(--indigo); margin-bottom: 26px; }}
    .matrix-wrap {{
      background: var(--white); border: 1.5px solid var(--line);
      border-radius: 20px; overflow: hidden;
      box-shadow: 0 12px 30px rgba(20,30,70,0.06);
      margin-bottom: 24px;
    }}
    table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
    th {{
      background: var(--indigo); color: #FFFFFF;
      padding: 24px 18px; font-size: {'19px' if fa else '18px'}; font-weight: 800;
      text-align: {'right' if fa else 'left'};
      border-bottom: 3px solid #0D1533;
    }}
    th.th-fob {{ background: var(--cobalt); }}
    th.th-cif {{ background: var(--copper); }}
    td {{
      padding: 28px 18px; font-size: {'19px' if fa else '18px'}; font-weight: 600;
      line-height: 1.42; color: var(--ink);
      border-bottom: 1px solid var(--line); vertical-align: middle;
    }}
    tr:last-child td {{ border-bottom: none; }}
    td.td-k {{ background: #F8FAFC; font-weight: 800; color: var(--indigo); width: 24%; }}
    td.td-fob {{ background: #F0F6FF; color: #1E3A8A; font-weight: 700; }}
    td.td-cif {{ background: #FFF8F3; color: #7C2D12; font-weight: 700; }}
    .callout {{
      background: var(--indigo); color: #F8FAFC;
      border-{'right' if fa else 'left'}: 6px solid var(--copper-bright);
      border-radius: 16px; padding: 28px 30px;
      font-size: {'19px' if fa else '18px'}; font-weight: 600; line-height: 1.55;
    }}
    """
    body = f"""
    <div class="canvas pad">
      <div class="topbar">
        <div class="pill pill-indigo">{eyebrow}</div>
        <div class="slide-idx mono">{idx}</div>
      </div>
      <div class="display h2">{title}</div>
      <div class="matrix-wrap">
        <table>
          <thead><tr>{th_html}</tr></thead>
          <tbody>{tr_html}</tbody>
        </table>
      </div>
      <div class="callout">{note}</div>
      <div class="footer">
        <div class="lw-light">{signature()}</div>
        <div class="url-tag mono">linkwinco.com</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

# ---------------- SLIDE 3 (THE 3 HIDDEN TRAPS) ----------------
def slide3(lang):
    fa = (lang == "fa")
    eyebrow = "تله‌های واقعی خرید از چین" if fa else "WHERE BUYERS ACTUALLY LOSE MONEY"
    idx = "صفحه ۳ از ۵" if fa else "03 / 05"
    title = (
        "۳ خطای پرهزینه در پیش‌فاکتورهای EXW و CIF"
        if fa else
        "3 Hidden Cost & Risk Traps in EXW and CIF"
    )
    cards = (
        [
            ("۰۱", "تلهٔ مجوز صادرات در EXW", "در EXW بارگیری روی کامیون و تشریفات گمرک صادراتی چین با خریدار است. اگر کارخانه مجوز صادرات نداشته باشد یا نمایندهٔ محلی در چین نداشته باشید، کالا همان ابتدا متوقف می‌شود."),
            ("۰۲", "باور غلط دربارهٔ ریسک و بیمهٔ CIF", "بسیاری تصور می‌کنند در CIF تا رسیدن بار به بندر مقصد، ریسک با فروشنده است؛ اما طبق ICC ریسک روی عرشه در بندر چین به شما منتقل می‌شود و فروشنده فقط ملزم به بیمهٔ حداقل (کلوز C) است."),
            ("۰۳", "تلهٔ «کرایهٔ خیلی ارزان» در CIF (به‌ویژه LCL)", "برخی کرایه‌های بسیار پایین CIF، هزینهٔ اصلی را به بندر مقصد منتقل می‌کنند و هنگام تحویل ترخیصیه، مبالغ سنگین DTHC، CISF و DO از خریدار مطالبه می‌شود.")
        ]
        if fa else
        [
            ("01", "The EXW Export-Clearance Bottleneck", "Under EXW, loading onto the pickup truck and China export customs fall on the buyer. If a factory lacks an export license and you have no local China agent, cargo stalls at the gate."),
            ("02", "The CIF Risk & Minimum-Insurance Myth", "Many buyers assume CIF keeps risk on the seller until destination. Under ICC rules, risk passes on board at the Chinese loading port — and CIF only mandates minimum Clause C cover."),
            ("03", "The ‘$0 Freight’ CIF Destination-Fee Trap", "Ultra-cheap CIF ocean rates (especially on LCL cargo) often shift margin to destination agents, hitting buyers with inflated DTHC, CISF, and Delivery Order (DO) release fees.")
        ]
    )
    cards_html = "".join(
        f"""<div class="tcard">
          <div class="tnum mono">{n}</div>
          <div class="tbody">
            <div class="display ttitle">{t}</div>
            <div class="tdesc">{d}</div>
          </div>
        </div>"""
        for n, t, d in cards
    )
    extra = f"""
    .h2 {{ font-size: {'38px' if fa else '36px'}; font-weight: 800; line-height: 1.24; color: var(--indigo); margin-bottom: 20px; }}
    .banner {{
      height: 260px; border-radius: 18px; overflow: hidden; position: relative;
      margin-bottom: 22px; border: 1.5px solid var(--line);
    }}
    .banner img {{ width: 100%; height: 100%; object-fit: cover; object-position: center 28%; }}
    .banner-tag {{
      position: absolute; bottom: 14px; {'right' if fa else 'left'}: 18px;
      background: rgba(20,30,70,0.88); color: #FDBA74;
      padding: 6px 14px; border-radius: 8px; font-size: 14px; font-weight: 700;
    }}
    .stack {{ display: flex; flex-direction: column; gap: 22px; }}
    .tcard {{
      background: var(--white); border: 1.5px solid var(--line);
      border-{'right' if fa else 'left'}: 6px solid var(--copper);
      border-radius: 16px; padding: 26px 26px;
      display: flex; align-items: flex-start; gap: 20px;
      box-shadow: 0 6px 18px rgba(20,30,70,0.04);
    }}
    .tnum {{
      flex: none; width: 52px; height: 52px; border-radius: 12px;
      background: var(--copper-soft); color: var(--copper);
      display: flex; align-items: center; justify-content: center;
      font-size: 22px; font-weight: 800;
    }}
    .ttitle {{ font-size: {'22px' if fa else '21px'}; font-weight: 800; color: var(--indigo); margin-bottom: 6px; }}
    .tdesc {{ font-size: {'18px' if fa else '17px'}; font-weight: 500; line-height: 1.52; color: var(--muted); }}
    """
    body = f"""
    <div class="canvas pad">
      <div class="topbar">
        <div class="pill pill-copper">{eyebrow}</div>
        <div class="slide-idx mono">{idx}</div>
      </div>
      <div class="display h2">{title}</div>
      <div class="banner">
        <img src="{PHOTO_WH}" alt="Warehouse inspection">
        <div class="banner-tag">{'بازرسی انبار و مدارک پیش از حمل · چین' if fa else 'PRE-SHIPMENT AUDIT · FACTORY TO PORT'}</div>
      </div>
      <div class="stack">{cards_html}</div>
      <div class="footer">
        <div class="lw-light">{signature()}</div>
        <div class="url-tag mono">linkwinco.com</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

# ---------------- SLIDE 4 (DECISION PLAYBOOK) ----------------
def slide4(lang):
    fa = (lang == "fa")
    eyebrow = "راهنمای انتخاب · فصل اول ۲۰۲۷" if fa else "Q1 2027 DECISION PLAYBOOK"
    idx = "صفحه ۴ از ۵" if fa else "04 / 05"
    title = (
        "کدام قاعده برای سفارش بعدی شما بهتر است؟"
        if fa else
        "Which Incoterm Should You Choose?"
    )
    items = (
        [
            ("FOB / FCA", "پیشنهاد اول برای بیشتر خریداران", "cobalt",
             "بهترین توازن بین ریسک و شفافیت قیمت: فروشنده گمرک صادراتی چین را انجام می‌دهد و شما با فورواردر خودتان کرایهٔ دریایی و هزینه‌های مقصد را از قبل قطعی می‌کنید."),
            ("EXW", "فقط با نمایندهٔ فعال در چین", "indigo",
             "زمانی منطقی است که بار چند کارخانه را در گوانگژو یا ایوو تجمیع می‌کنید و تیم محلی یا فورواردر شما پیکاپ، بارگیری و صادرات چین را کامل مدیریت می‌کند."),
            ("CIF", "فقط با لیست مکتوب هزینه‌های مقصد", "copper",
             "پیش از واریز پیش‌پرداخت، ریز مکتوب هزینه‌های بندر مقصد (DTHC، CISF، DO) و نوع بیمه‌نامه (کلوز A به‌جای C) را بگیرید و با قیمت FOB مقایسه کنید.")
        ]
        if fa else
        [
            ("FOB / FCA", "DEFAULT FOR MOST IMPORTERS", "cobalt",
             "Best balance of risk and price control: the supplier clears China export customs while your own forwarder locks in transparent ocean freight and known destination fees."),
            ("EXW", "ONLY WITH A CHINA-BASED AGENT", "indigo",
             "Makes sense when consolidating cargo from multiple factories in Guangzhou or Yiwu — provided your local agent or forwarder handles pickup, loading, and export clearance."),
            ("CIF", "ONLY WITH WRITTEN DEST. FEES", "copper",
             "Never sign on headline ocean freight alone. Demand a written breakdown of destination charges (DTHC, CISF, DO) and verify Clause A vs. C insurance against an FOB quote.")
        ]
    )
    rows_html = "".join(
        f"""<div class="pcard p-{cls}">
          <div class="phead">
            <span class="pcode mono">{code}</span>
            <span class="pbadge b-{cls}">{badge}</span>
          </div>
          <div class="pdesc">{desc}</div>
        </div>"""
        for code, badge, cls, desc in items
    )
    extra = f"""
    .h2 {{ font-size: {'38px' if fa else '36px'}; font-weight: 800; line-height: 1.24; color: var(--indigo); margin-bottom: 20px; }}
    .strip {{
      height: 245px; border-radius: 18px; overflow: hidden; margin-bottom: 22px;
      border: 1.5px solid var(--line); position: relative;
    }}
    .strip img {{ width: 100%; height: 100%; object-fit: cover; object-position: center 50%; }}
    .pstack {{ display: flex; flex-direction: column; gap: 22px; }}
    .pcard {{
      background: var(--white); border: 1.5px solid var(--line);
      border-radius: 16px; padding: 26px 26px;
      box-shadow: 0 6px 18px rgba(20,30,70,0.04);
    }}
    .p-cobalt {{ border-{'right' if fa else 'left'}: 7px solid var(--cobalt); background: #F8FBFF; }}
    .p-indigo {{ border-{'right' if fa else 'left'}: 7px solid var(--indigo); }}
    .p-copper {{ border-{'right' if fa else 'left'}: 7px solid var(--copper); background: #FFFAF6; }}
    .phead {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px; }}
    .pcode {{ font-size: 26px; font-weight: 800; color: var(--indigo); direction: ltr; }}
    .pbadge {{
      padding: 6px 14px; border-radius: 999px; font-size: {'15px' if fa else '13px'}; font-weight: 800;
    }}
    .b-cobalt {{ background: var(--cobalt); color: #FFFFFF; }}
    .b-indigo {{ background: var(--slate-soft); color: var(--indigo); }}
    .b-copper {{ background: var(--copper-soft); color: var(--copper); }}
    .pdesc {{ font-size: {'18px' if fa else '17.5px'}; font-weight: 500; line-height: 1.54; color: #334155; }}
    """
    body = f"""
    <div class="canvas pad">
      <div class="topbar">
        <div class="pill pill-cobalt">{eyebrow}</div>
        <div class="slide-idx mono">{idx}</div>
      </div>
      <div class="display h2">{title}</div>
      <div class="strip"><img src="{PHOTO_SHIP}" alt="Container vessel at sea"></div>
      <div class="pstack">{rows_html}</div>
      <div class="footer">
        <div class="lw-light">{signature()}</div>
        <div class="url-tag mono">linkwinco.com</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

# ---------------- SLIDE 5 (EXECUTIVE CTA CLOSING CARD) ----------------
def slide5(lang):
    fa = (lang == "fa")
    eyebrow = "چک‌لیست پیش از امضای پیش‌فاکتور" if fa else "PRE-PROFORMA BUYER CHECKLIST"
    idx = "صفحه ۵ از ۵" if fa else "05 / 05"
    title = (
        "پیش از واریز پیش‌پرداخت،<br>این ۳ مورد را قطعی کنید."
        if fa else
        "Lock These 3 Checks Before<br>Paying Your Q1 Deposit."
    )
    checks = (
        [
            "قیمت تمام‌شدهٔ FOB را همیشه در کنار CIF مقایسه کنید.",
            "برای هر پیشنهاد CIF، ریز مکتوب هزینه‌های مقصد (DTHC / CISF / DO) را بگیرید.",
            "نام دقیق بندر تحویل، نسخهٔ Incoterms 2020 و سطح بیمه (کلوز A یا C) را در قرارداد قید کنید."
        ]
        if fa else
        [
            "Always benchmark total landed cost on FOB vs. CIF side by side.",
            "Get written destination charges (DTHC, CISF, DO) before accepting any CIF quote.",
            "State the exact port, ‘Incoterms® 2020’, and insurance clause (A vs. C) on the PI."
        ]
    )
    checks_html = "".join(
        f"<div class='chk'><span class='chk-dot'>✓</span><span>{c}</span></div>"
        for c in checks
    )
    cta_title = "این راهنما را برای سفارش بعدی سیو کن · برای همکارت بفرست" if fa else "SAVE FOR YOUR NEXT PO · SHARE WITH PROCUREMENT"
    cta_sub = "منبع‌یابی مستقیم، بازرسی پیش از حمل و هماهنگی FOB/EXW از گوانگژو — دایرکت بدهید:" if fa else "Direct China sourcing, pre-shipment QC & transparent FOB/EXW shipping from Guangzhou:"

    extra = f"""
    .dark-canvas {{
      background: linear-gradient(155deg, #141E46 0%, #0D1533 100%);
      color: #FFFFFF;
    }}
    .lw-echo {{ --lw-echo: #FFFFFF; --lw-echo-op: 0.045; }}
    .h2 {{
      font-size: {'46px' if fa else '44px'}; font-weight: 800;
      line-height: {'1.30' if fa else '1.16'}; color: #FFFFFF;
      margin-bottom: 34px; position: relative; z-index: 2;
    }}
    .chks {{
      display: flex; flex-direction: column; gap: 18px;
      margin-bottom: 36px; position: relative; z-index: 2;
    }}
    .chk {{
      background: rgba(255,255,255,0.07);
      border: 1.5px solid rgba(255,255,255,0.16);
      border-radius: 16px; padding: 22px 26px;
      display: flex; align-items: center; gap: 18px;
      font-size: {'21px' if fa else '20px'}; font-weight: 600;
      line-height: 1.48; color: #F8FAFC;
    }}
    .chk-dot {{
      flex: none; width: 38px; height: 38px; border-radius: 10px;
      background: var(--copper-bright); color: #0D1533;
      display: flex; align-items: center; justify-content: center;
      font-size: 20px; font-weight: 900;
    }}
    .cta-box {{
      background: linear-gradient(90deg, #C2591A 0%, #D96B27 100%);
      border-radius: 18px; padding: 26px 30px;
      text-align: center; position: relative; z-index: 2;
      box-shadow: 0 14px 32px rgba(0,0,0,0.28);
    }}
    .cta-t {{ font-size: {'21px' if fa else '19px'}; font-weight: 800; color: #FFFFFF; margin-bottom: 8px; }}
    .cta-s {{ font-size: {'17px' if fa else '16px'}; font-weight: 500; color: #FFF7ED; margin-bottom: 12px; }}
    .cta-u {{ font-size: 30px; font-weight: 800; color: #FFFFFF; direction: ltr; }}
    """
    body = f"""
    <div class="canvas pad dark-canvas">
      {echo("left" if fa else "right")}
      <div class="topbar" style="border-color:rgba(255,255,255,0.16);position:relative;z-index:2;">
        <div class="pill" style="background:rgba(224,122,58,0.22);color:#FDBA74;border:1px solid rgba(253,186,116,0.35);">{eyebrow}</div>
        <div class="slide-idx mono" style="color:#94A3B8;">{idx}</div>
      </div>
      <div class="display h2">{title}</div>
      <div class="chks">{checks_html}</div>
      <div class="cta-box">
        <div class="cta-t">{cta_title}</div>
        <div class="cta-s">{cta_sub}</div>
        <div class="cta-u mono">linkwinco.com</div>
      </div>
      <div class="footer-dark" style="position:relative;z-index:2;">
        <div class="lw-dark">{signature()}</div>
        <div class="url-tag-dark mono">Guangzhou · China</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

# ---------------- WECHAT MOMENTS (1080x1440 PORTRAIT EN) ----------------
def wechat_moments():
    extra = """
    .wc-hero {
      height: 440px; position: relative; overflow: hidden; background: #0D1533;
    }
    .wc-hero img { width: 100%; height: 100%; object-fit: cover; object-position: center 45%; }
    .wc-scrim {
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(13,21,51,0.45) 0%, rgba(20,30,70,0.96) 100%);
    }
    .wc-hero-txt {
      position: absolute; left: 52px; right: 52px; bottom: 30px; color: #FFFFFF;
    }
    .wc-eyebrow {
      display: inline-block; background: #C2591A; color: #FFFFFF;
      padding: 6px 14px; border-radius: 999px; font-size: 13px; font-weight: 800;
      letter-spacing: 0.05em; margin-bottom: 14px;
    }
    .wc-h1 { font-size: 40px; font-weight: 800; line-height: 1.15; margin-bottom: 10px; }
    .wc-h1 span { color: #FDBA74; }
    .wc-sub { font-size: 18px; color: #CBD5E1; font-weight: 500; }
    .wc-body {
      flex: 1; padding: 32px 52px 34px 52px; display: flex; flex-direction: column; gap: 24px;
    }
    .wc-table {
      background: #FFFFFF; border: 1.5px solid #D8E0EE; border-radius: 16px; overflow: hidden;
    }
    table { width: 100%; border-collapse: collapse; table-layout: fixed; }
    th {
      background: #141E46; color: #FFFFFF; padding: 18px 16px;
      font-size: 16px; font-weight: 800; text-align: left;
    }
    th.fob { background: #1D4ED8; }
    th.cif { background: #C2591A; }
    td {
      padding: 20px 16px; font-size: 16px; font-weight: 600;
      border-bottom: 1px solid #E2E8F0; color: #141E46; line-height: 1.38;
    }
    tr:last-child td { border-bottom: none; }
    td.k { background: #F8FAFC; font-weight: 800; width: 25%; }
    td.fob { background: #F0F6FF; color: #1E3A8A; font-weight: 700; }
    td.cif { background: #FFF8F3; color: #7C2D12; font-weight: 700; }
    .wc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
    .wc-card {
      background: #FFFFFF; border: 1.5px solid #D8E0EE;
      border-top: 5px solid #C2591A; border-radius: 14px; padding: 24px 24px;
    }
    .wc-card.blue { border-top-color: #1D4ED8; }
    .wc-ct { font-size: 17px; font-weight: 800; color: #141E46; margin-bottom: 6px; }
    .wc-cd { font-size: 15px; color: #475569; line-height: 1.48; font-weight: 500; }
    .wc-rule {
      background: #141E46; color: #FFFFFF; border-radius: 14px;
      padding: 24px 26px; font-size: 17px; line-height: 1.54; font-weight: 600;
      border-left: 6px solid #E07A3A;
    }
    """
    body = f"""
    <div class="canvas">
      <div class="wc-hero">
        <img src="{PHOTO_PORT}" alt="Container port">
        <div class="wc-scrim"></div>
        <div class="wc-hero-txt">
          <div class="wc-eyebrow mono">ICC INCOTERMS® 2020 · Q1 2027 BRIEFING</div>
          <div class="display wc-h1">EXW vs. FOB vs. <span>CIF</span>:<br>Where China Importers Lose Margin</div>
          <div class="wc-sub">Verified ICC risk transfer, insurance & destination-charge rules before signing 2027 POs.</div>
        </div>
      </div>
      <div class="wc-body">
        <div class="wc-table">
          <table>
            <thead>
              <tr><th>Obligation</th><th>EXW</th><th class="fob">FOB (Control ✓)</th><th class="cif">CIF (Watch Traps)</th></tr>
            </thead>
            <tbody>
              <tr><td class="k">Risk Passes</td><td>Factory gate</td><td class="fob">On board, China port</td><td class="cif">On board, China port!</td></tr>
              <tr><td class="k">Export Customs</td><td>Buyer</td><td class="fob">Seller</td><td class="cif">Seller</td></tr>
              <tr><td class="k">Freight & Ins.</td><td>Buyer</td><td class="fob">Buyer (transparent)</td><td class="cif">Seller (Clause C min.)</td></tr>
              <tr><td class="k">Dest. Charges</td><td>Buyer (known)</td><td class="fob">Buyer (known)</td><td class="cif">Buyer (DTHC/CISF/DO)</td></tr>
            </tbody>
          </table>
        </div>
        <div class="wc-grid">
          <div class="wc-card">
            <div class="display wc-ct">The CIF Destination Trap</div>
            <div class="wc-cd">“$0 freight” CIF quotes often shift fees to destination agents — hitting buyers with steep DTHC, CISF & DO fees at release.</div>
          </div>
          <div class="wc-card blue">
            <div class="display wc-ct">Smart Default: FOB / FCA</div>
            <div class="wc-cd">Supplier clears China export customs; your forwarder locks transparent ocean freight & destination costs upfront.</div>
          </div>
        </div>
        <div class="wc-rule">
          Q1 2027 Rule: Compare total landed cost on FOB vs. CIF, and require written destination fees + Clause A vs. C insurance before deposit.
        </div>
        <div class="footer" style="padding-top:14px;">
          <div class="lw-light">{signature()}</div>
          <div class="url-tag mono">linkwinco.com</div>
        </div>
      </div>
    </div>
    """
    return wrap_html("en", 1080, 1440, body, extra)

# ---------------- X GRAPHIC (1600x900 16:9 EN) ----------------
def x_post_en():
    extra = """
    .x-wrap {
      width: 1600px; height: 900px; display: grid; grid-template-columns: 650px 950px;
    }
    .x-left {
      position: relative; background: #141E46; color: #FFFFFF;
      padding: 50px 48px 42px 52px; display: flex; flex-direction: column; overflow: hidden;
    }
    .x-bg {
      position: absolute; inset: 0; opacity: 0.24;
    }
    .x-bg img { width: 100%; height: 100%; object-fit: cover; }
    .x-scrim {
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(13,21,51,0.72) 0%, rgba(20,30,70,0.96) 65%);
    }
    .x-lc { position: relative; z-index: 2; display: flex; flex-direction: column; height: 100%; }
    .x-pill {
      display: inline-block; align-self: flex-start;
      background: #C2591A; color: #FFFFFF; padding: 7px 16px; border-radius: 999px;
      font-size: 14px; font-weight: 800; letter-spacing: 0.05em; margin-bottom: 24px;
    }
    .x-h1 { font-size: 46px; font-weight: 800; line-height: 1.14; margin-bottom: 18px; }
    .x-h1 span { color: #FDBA74; }
    .x-sub { font-size: 20px; color: #CBD5E1; line-height: 1.48; font-weight: 500; margin-bottom: 28px; }
    .x-takeaway {
      background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.18);
      border-left: 5px solid #E07A3A; border-radius: 12px; padding: 18px 20px;
      font-size: 17px; color: #F8FAFC; line-height: 1.46; font-weight: 600;
    }
    .x-right {
      background: #F5F7FB; padding: 48px 52px 42px 48px;
      display: flex; flex-direction: column; justify-content: space-between;
    }
    .x-rh { font-size: 26px; font-weight: 800; color: #141E46; margin-bottom: 18px; }
    .x-tbl {
      background: #FFFFFF; border: 1.5px solid #D8E0EE; border-radius: 16px; overflow: hidden;
      box-shadow: 0 10px 26px rgba(20,30,70,0.06); margin-bottom: 20px;
    }
    table { width: 100%; border-collapse: collapse; table-layout: fixed; }
    th {
      background: #141E46; color: #FFFFFF; padding: 22px 18px;
      font-size: 17px; font-weight: 800; text-align: left;
    }
    th.fob { background: #1D4ED8; }
    th.cif { background: #C2591A; }
    td {
      padding: 24px 18px; font-size: 17px; font-weight: 600;
      border-bottom: 1px solid #E2E8F0; color: #141E46; line-height: 1.40;
    }
    tr:last-child td { border-bottom: none; }
    td.k { background: #F8FAFC; font-weight: 800; width: 24%; }
    td.fob { background: #F0F6FF; color: #1E3A8A; font-weight: 700; }
    td.cif { background: #FFF8F3; color: #7C2D12; font-weight: 700; }
    .x-cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
    .xc {
      background: #FFFFFF; border: 1.5px solid #D8E0EE; border-radius: 14px; padding: 24px 22px;
    }
    .xc-t { font-size: 15px; font-weight: 800; color: #141E46; margin-bottom: 4px; }
    .xc-d { font-size: 14px; color: #475569; line-height: 1.42; font-weight: 500; }
    .x-src { font-size: 13px; color: #64748B; font-weight: 600; margin-top: 12px; }
    """
    body = f"""
    <div class="x-wrap">
      <div class="x-left">
        <div class="x-bg"><img src="{PHOTO_PORT}" alt="Port"></div>
        <div class="x-scrim"></div>
        <div class="x-lc">
          <div class="x-pill mono">ICC INCOTERMS® 2020 · 1 JAN 2027</div>
          <div class="display x-h1">Why ‘Cheaper’ <span>CIF</span> Quotes Often Cost More at Port.</div>
          <div class="x-sub">EXW vs. FOB vs. CIF: risk transfer, insurance & hidden destination charges for China importers.</div>
          <div class="x-takeaway">
            Key Trap: On CIF, cargo risk STILL passes on board at the Chinese loading port — and “$0 freight” offers often trigger steep DTHC, CISF & DO fees at release.
          </div>
          <div class="footer-dark">
            <div class="lw-dark">{signature()}</div>
            <div class="url-tag-dark mono">linkwinco.com</div>
          </div>
        </div>
      </div>
      <div class="x-right">
        <div>
          <div class="display x-rh">Official ICC Incoterms® 2020 Comparison</div>
          <div class="x-tbl">
            <table>
              <thead>
                <tr><th>Stage</th><th>EXW</th><th class="fob">FOB ✓</th><th class="cif">CIF</th></tr>
              </thead>
              <tbody>
                <tr><td class="k">Risk Passes</td><td>Factory door</td><td class="fob">On board, China port</td><td class="cif">On board, China port!</td></tr>
                <tr><td class="k">Export Customs</td><td>Buyer</td><td class="fob">Seller</td><td class="cif">Seller</td></tr>
                <tr><td class="k">Freight & Ins.</td><td>Buyer</td><td class="fob">Buyer (full control)</td><td class="cif">Seller (Clause C min.)</td></tr>
                <tr><td class="k">Dest. Charges</td><td>Buyer (known)</td><td class="fob">Buyer (known)</td><td class="cif">Buyer (DTHC/CISF/DO)</td></tr>
              </tbody>
            </table>
          </div>
          <div class="x-cards">
            <div class="xc" style="border-top:4px solid #141E46;">
              <div class="xc-t">EXW</div>
              <div class="xc-d">Use only with a China agent handling pickup & export customs.</div>
            </div>
            <div class="xc" style="border-top:4px solid #1D4ED8;">
              <div class="xc-t">FOB / FCA</div>
              <div class="xc-d">Default for most buyers: transparent ocean freight & port fees.</div>
            </div>
            <div class="xc" style="border-top:4px solid #C2591A;">
              <div class="xc-t">CIF</div>
              <div class="xc-d">Get written DTHC/CISF/DO fees & Clause A insurance first.</div>
            </div>
          </div>
        </div>
        <div class="x-src">Sources: International Chamber of Commerce (ICC Incoterms® 2020), Trade.gov, China Justice Observer · Verified 1 Jan 2027</div>
      </div>
    </div>
    """
    return wrap_html("en", 1600, 900, body, extra)

def main():
    jobs = []
    for lang in ("fa", "en"):
        for idx, fn in enumerate([slide1, slide2, slide3, slide4, slide5], 1):
            html = fn(lang)
            hpath = os.path.join(BASE, lang, f"slide-0{idx}.html")
            ppath = os.path.join(BASE, lang, f"slide-0{idx}.png")
            open(hpath, "w", encoding="utf-8").write(html)
            jobs.append((hpath, ppath, 1080, 1350))

    wc_html = wechat_moments()
    wc_h = os.path.join(BASE, "wechat/wechat-moments-en.html")
    wc_p = os.path.join(BASE, "wechat/wechat-moments-en.png")
    open(wc_h, "w", encoding="utf-8").write(wc_html)
    jobs.append((wc_h, wc_p, 1080, 1440))

    x_html = x_post_en()
    x_h = os.path.join(BASE, "x/x-post-en.html")
    x_p = os.path.join(BASE, "x/x-post-en.png")
    open(x_h, "w", encoding="utf-8").write(x_html)
    jobs.append((x_h, x_p, 1600, 900))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox"])
        for hpath, ppath, w, h in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.goto("file://" + hpath, wait_until="load")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=ppath)
            page.close()
            print(f"Rendered {os.path.relpath(ppath, BASE)} ({w}x{h})")
        browser.close()

if __name__ == "__main__":
    main()
