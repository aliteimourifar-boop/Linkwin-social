#!/usr/bin/env python3
"""2026-12-31 — China Dec 2026 Official NBS PMI: Production 51.2 vs Factory-Gate Prices 45.2.
Art direction: Architectural Titanium & Electric Teal (Swiss Industrial Editorial).
Generates:
  - fa/slide-01..05.png (1080x1350, Persian RTL, Vazirmatn)
  - en/slide-01..05.png (1080x1350, English LTR, Outfit + IBM Plex Sans)
  - wechat/wechat-moments-en.png (1080x1440, English standalone)
  - x/x-post-en.png (1600x900, English 16:9 landscape for Linky X)
"""
import os, sys, json
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo
from render import CHECK_JS

BASE = os.path.join(ROOT, "posts/2026-12-31")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
PHOTO_ROBOT = f"file://{BASE}/assets/mixkit-47257-robot-production-line.jpg"
PHOTO_LAB = f"file://{BASE}/assets/mixkit-22032-engineering-staff-factory.jpg"
FD = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def pnum(s):
    return str(s).translate(FD)

def base_css(lang, w, h):
    fa = (lang == "fa")
    fonts = ""
    for wt, name in [(400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold")]:
        fonts += f"@font-face{{font-family:'Vazirmatn';src:url('file://{BASE}/assets/Vazirmatn-{name}.ttf');font-weight:{wt};}}\n"
    fonts += f"""
    @font-face{{font-family:'Outfit';src:url('file://{ROOT}/fonts/outfit/Outfit-VariableFont_wght.ttf');font-weight:100 900;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/lib/ibm-plex-sans-latin-400-normal.woff2');font-weight:400;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/ibm-plex-sans/IBMPlexSans-Medium.ttf');font-weight:500;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/inter-latin-700-normal.woff2');font-weight:700;}}
    @font-face{{font-family:'IBMPlexSans';src:url('file://{ROOT}/fonts/inter-latin-800-normal.woff2');font-weight:800;}}
    """
    return fonts + MARK_CSS + f"""
    :root {{
      --bg: #F1F4F7;
      --surface: #FFFFFF;
      --surface-alt: #E6ECF2;
      --ink: #0F172A;
      --muted: #475569;
      --line: #CBD5E1;
      --teal: #0D9488;
      --teal-dark: #0F766E;
      --teal-soft: #CCFBF1;
      --ochre: #D97706;
      --ochre-dark: #B45309;
      --ochre-soft: #FEF3C7;
      --slate-deep: #111827;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: var(--bg); color: var(--ink); }}
    body {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"IBMPlexSans", sans-serif'};
      direction: {'rtl' if fa else 'ltr'};
      -webkit-font-smoothing: antialiased;
      position: relative;
    }}
    .display {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"Outfit", sans-serif'};
      letter-spacing: {'0' if fa else '-0.025em'};
    }}
    .mono {{
      font-variant-numeric: tabular-nums;
      letter-spacing: 0;
    }}
    .card {{
      width: 100%; height: 100%;
      padding: 46px 54px 40px 54px;
      display: flex; flex-direction: column; justify-content: space-between;
      position: relative; z-index: 2;
    }}
    .topbar {{
      display: flex; justify-content: space-between; align-items: center;
      padding-bottom: 16px; border-bottom: 2px solid var(--ink);
      font-size: 19px; font-weight: 700; color: var(--muted);
    }}
    .tag-pill {{
      display: inline-flex; align-items: center; gap: 8px;
      background: var(--ink); color: #FFFFFF;
      padding: 6px 16px; border-radius: 6px;
      font-size: 17px; font-weight: 700;
      letter-spacing: {'0' if fa else '0.04em'};
    }}
    .tag-pill.teal {{ background: var(--teal-dark); }}
    .tag-pill.ochre {{ background: var(--ochre-dark); }}
    .footer {{
      display: flex; justify-content: space-between; align-items: center;
      padding-top: 16px; border-top: 1.5px solid var(--line);
      font-size: 17px; color: var(--muted); font-weight: 600;
    }}
    .panel {{
      background: var(--surface);
      border: 1.5px solid var(--line);
      border-radius: 16px;
      padding: 24px 28px;
    }}
    .grid-bg {{
      position: absolute; inset: 0; z-index: 0; pointer-events: none;
      background-image: linear-gradient(to right, rgba(15,23,42,0.035) 1px, transparent 1px),
                        linear-gradient(to bottom, rgba(15,23,42,0.035) 1px, transparent 1px);
      background-size: 54px 54px;
    }}
    """

def slide_wrap(lang, w, h, body_html, extra_css=""):
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='fa' else 'ltr'}"><head><meta charset="utf-8"><style>{base_css(lang,w,h)}{extra_css}</style></head><body><div class="grid-bg"></div>{body_html}</body></html>"""

def mark_footer(lang, page_txt, url_txt="linkwinco.com"):
    sig = f'<div style="--lw-sig-h:32px;--lw-seal:#0D9488;--lw-ink:#0F172A;">{signature()}</div>'
    return f"""
    <div class="footer">
      <div style="display:flex;align-items:center;gap:14px;">{sig}</div>
      <div class="mono" style="color:var(--ink);font-weight:700;">{url_txt}</div>
      <div class="mono">{page_txt}</div>
    </div>
    """

def build_carousel(lang):
    fa = (lang == "fa")
    slides = []

    # ---- SLIDE 1: 2-SECOND STOP HOOK ----
    if fa:
        top_l, top_r = "گزارش رسمی PMI چین · دسامبر ۲۰۲۶", "۱۰ دی ۱۴۰۵ · ۳۱ دسامبر ۲۰۲۶"
        kicker = "دادهٔ رسمی ادارهٔ ملی آمار چین (NBS)"
        h1 = "تولید کارخانه‌های چین بالا رفت،<br>اما قیمت درب کارخانه پایین آمد!"
        sub = "چرا خریداران در شروع ۲۰۲۷ دست بالا را در چانه‌زنی دارند؟"
        m1_lbl, m1_val, m1_note = "شاخص تولید کارخانه‌ها", "۵۱.۲", "↑ ۰.۷+ واحد · منطقهٔ رشد"
        m2_lbl, m2_val, m2_note = "شاخص قیمت درب کارخانه", "۴۵.۲", "↓ افت قیمت فروش کارخانه"
        swipe = "ورق بزنید: اعداد رسمی + نقشهٔ چانه‌زنی پیش از سال نو چینی ←"
        pg1 = "۰۱ / ۰۵"
    else:
        top_l, top_r = "CHINA OFFICIAL PMI · DEC 2026", "31 DEC 2026 · NBS DATA"
        kicker = "OFFICIAL NBS RELEASE · JUST OUT TODAY"
        h1 = "China Factory Output Hit 51.2.<br>Factory-Gate Prices Fell to 45.2."
        sub = "Why Q1 2027 buyers hold real negotiation leverage before Chinese New Year."
        m1_lbl, m1_val, m1_note = "PRODUCTION SUB-INDEX", "51.2", "↑ +0.7 pts · Expanding faster"
        m2_lbl, m2_val, m2_note = "FACTORY-GATE PRICE INDEX", "45.2", "↓ Lower ex-factory pricing"
        swipe = "Swipe for the official breakdown & 4-step Q1 negotiation playbook →"
        pg1 = "01 / 05"

    s1 = f"""
    <div class="card">
      <div class="topbar">
        <span class="tag-pill teal">{top_l}</span>
        <span class="mono">{top_r}</span>
      </div>

      <div style="display:flex;flex-direction:column;gap:22px;margin:14px 0;">
        <div style="position:relative;height:390px;border-radius:18px;overflow:hidden;border:2px solid var(--ink);">
          <img src="{PHOTO_ROBOT}" style="width:100%;height:100%;object-fit:cover;object-position:center;filter:contrast(1.04) saturate(0.92);" />
          <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,23,42,0.12) 0%, rgba(15,23,42,0.72) 100%);"></div>
          <div style="position:absolute;bottom:22px;{'right:26px;left:26px;' if fa else 'left:26px;right:26px;'}display:flex;justify-content:space-between;align-items:flex-end;">
            <span style="background:rgba(13,148,136,0.94);color:#fff;padding:7px 16px;border-radius:8px;font-size:18px;font-weight:700;">{kicker}</span>
            <span class="mono" style="color:rgba(255,255,255,0.9);font-size:16px;font-weight:600;">NBS · XINHUA · CHINA DAILY</span>
          </div>
        </div>

        <h1 class="display" style="font-size:{'49px' if fa else '46px'};line-height:{'1.32' if fa else '1.14'};font-weight:800;color:var(--ink);">{h1}</h1>
        <p style="font-size:{'24px' if fa else '23px'};line-height:1.45;color:var(--muted);font-weight:500;">{sub}</p>

        <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;">
          <div class="panel" style="border-top:6px solid var(--teal);padding:20px 24px;">
            <div style="font-size:17px;font-weight:700;color:var(--teal-dark);">{m1_lbl}</div>
            <div class="display mono" style="font-size:74px;font-weight:800;color:var(--teal-dark);line-height:1.05;margin:6px 0;">{m1_val}</div>
            <div style="font-size:17px;font-weight:600;color:var(--ink);">{m1_note}</div>
          </div>
          <div class="panel" style="border-top:6px solid var(--ochre);padding:20px 24px;">
            <div style="font-size:17px;font-weight:700;color:var(--ochre-dark);">{m2_lbl}</div>
            <div class="display mono" style="font-size:74px;font-weight:800;color:var(--ochre-dark);line-height:1.05;margin:6px 0;">{m2_val}</div>
            <div style="font-size:17px;font-weight:600;color:var(--ink);">{m2_note}</div>
          </div>
        </div>

        <div style="background:var(--ink);color:#FFFFFF;padding:15px 22px;border-radius:12px;font-size:{'19px' if fa else '18px'};font-weight:700;display:flex;justify-content:space-between;align-items:center;">
          <span>{swipe}</span>
        </div>
      </div>

      {mark_footer(lang, pg1)}
    </div>
    """
    slides.append(slide_wrap(lang, 1080, 1350, s1))

    # ---- SLIDE 2: THE 5 KEY NBS SUB-INDICES ----
    if fa:
        t2_l, t2_r = "شکاف تولید و قیمت · اعداد رسمی", "آستانهٔ رشد = ۵۰.۰"
        h2 = "پنج شاخص کلیدی کارخانه‌های چین در دسامبر ۲۰۲۶"
        lead2 = "خطوط تولید در حال کارند، اما هزینهٔ مواد اولیه و قیمت فروش کارخانه‌ها هر دو پایین‌تر از مرز ۵۰ قرار گرفته‌اند."
        rows2 = [
            ("شاخص تولید (Production)", "۵۱.۲", 51.2, "↑ از ۵۰.۵ در نوامبر · رشد سریع‌تر", "teal"),
            ("شاخص کل PMI تولیدی", "۴۹.۵", 49.5, "↑ از ۴۹.۴ در نوامبر · بهبود تدریجی", "slate"),
            ("سفارش‌های جدید (New Orders)", "۴۹.۳", 49.3, "↓ از ۴۹.۴ · تقاضای بازار هنوز محتاط", "slate"),
            ("قیمت خرید مواد اولیه", "۴۷.۱", 47.1, "↓ کاهش هزینهٔ ورودی کارخانه‌ها", "ochre"),
            ("قیمت درب کارخانه (Factory-Gate)", "۴۵.۲", 45.2, "↓ فضای واقعی برای چانه‌زنی خریدار", "ochre"),
        ]
        note2 = "برداشت تجاری: وقتی تولید بالای ۵۱ است اما سفارش جدید زیر ۵۰ و قیمت مواد ۴۷.۱ است، پذیرش افزایش قیمت بی‌دلیل روی پیش‌فاکتور ژانویه منطقی نیست."
        pg2 = "۰۲ / ۰۵"
    else:
        t2_l, t2_r = "THE OUTPUT-VS-PRICE GAP", "EXPANSION LINE = 50.0"
        h2 = "5 Official NBS Sub-Indices Every Buyer Should Read"
        lead2 = "Production lines are running faster, while input costs and factory-gate selling prices both sit well below 50."
        rows2 = [
            ("Production Sub-Index", "51.2", 51.2, "↑ Up from 50.5 in Nov · Expanding", "teal"),
            ("Headline Manufacturing PMI", "49.5", 49.5, "↑ Up from 49.4 in Nov · Edging higher", "slate"),
            ("New Orders Sub-Index", "49.3", 49.3, "↓ Down from 49.4 · Open order capacity", "slate"),
            ("Raw Material Purchase Prices", "47.1", 47.1, "↓ Softer commodity & input costs", "ochre"),
            ("Factory-Gate Selling Prices", "45.2", 45.2, "↓ Ex-factory price pressure favors buyers", "ochre"),
        ]
        note2 = "Commercial takeaway: Output is above 51 while new orders sit at 49.3 and input costs fell to 47.1—challenge unsupported January price hikes with hard data."
        pg2 = "02 / 05"

    bars_html = ""
    for lbl, val_s, val_f, desc, tone in rows2:
        pct = max(12, min(98, (val_f - 40.0) / 15.0 * 100.0))
        color = "var(--teal)" if tone == "teal" else ("var(--ochre)" if tone == "ochre" else "#475569")
        badge_bg = "var(--teal-soft)" if tone == "teal" else ("var(--ochre-soft)" if tone == "ochre" else "#E2E8F0")
        badge_fg = "var(--teal-dark)" if tone == "teal" else ("var(--ochre-dark)" if tone == "ochre" else "#1E293B")
        bars_html += f"""
        <div class="panel" style="padding:18px 24px;display:flex;flex-direction:column;gap:10px;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:{'22px' if fa else '21px'};font-weight:800;color:var(--ink);">{lbl}</div>
              <div style="font-size:17px;color:var(--muted);font-weight:500;margin-top:2px;">{desc}</div>
            </div>
            <div class="display mono" style="font-size:40px;font-weight:800;background:{badge_bg};color:{badge_fg};padding:4px 18px;border-radius:10px;min-width:110px;text-align:center;">{val_s}</div>
          </div>
          <div style="position:relative;height:14px;background:#E2E8F0;border-radius:99px;overflow:hidden;">
            <div style="width:{pct:.1f}%;height:100%;background:{color};border-radius:99px;"></div>
            <div style="position:absolute;top:0;bottom:0;{'right:66.7%;' if fa else 'left:66.7%;'}width:3px;background:var(--ink);opacity:0.8;"></div>
          </div>
        </div>
        """

    s2 = f"""
    <div class="card">
      <div class="topbar">
        <span class="tag-pill">{t2_l}</span>
        <span class="mono">{t2_r}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:16px;margin:12px 0;">
        <h2 class="display" style="font-size:{'40px' if fa else '38px'};font-weight:800;line-height:1.2;">{h2}</h2>
        <p style="font-size:{'20px' if fa else '19px'};color:var(--muted);line-height:1.45;">{lead2}</p>
        <div style="display:flex;flex-direction:column;gap:13px;">{bars_html}</div>
        <div style="background:var(--teal-soft);border:1.5px solid var(--teal);border-radius:14px;padding:18px 22px;font-size:{'19px' if fa else '18px'};line-height:1.5;font-weight:700;color:var(--teal-dark);">
          {note2}
        </div>
      </div>
      {mark_footer(lang, pg2)}
    </div>
    """
    slides.append(slide_wrap(lang, 1080, 1350, s2))

    # ---- SLIDE 3: FACTORY SIZE SPLIT & SECTOR HEAT ----
    if fa:
        t3_l, t3_r = "تفکیک اندازهٔ کارخانه و بخش‌های داغ", "NBS · ۳۱ دسامبر ۲۰۲۶"
        h3 = "کجا قدرت چانه‌زنی دارید و کجا صف تولید شلوغ است؟"
        col1_t = "۱. بر اساس اندازهٔ کارخانه"
        sizes = [
            ("کارخانه‌های بزرگ", "۵۰.۸", "↑ بازگشت به رشد (از ۴۹.۶)", "teal"),
            ("کارخانه‌های متوسط", "۴۸.۱", "↓ افت از ۴۹.۸ · مشتاق سفارش", "ochre"),
            ("کارخانه‌های کوچک", "۴۷.۰", "↓ افت از ۴۷.۸ · نیاز به بررسی ریسک", "ochre"),
        ]
        col2_t = "۲. بر اساس بخش صنعت"
        sectors = [
            ("غذا و نوشیدنی، دارو، ماشین‌آلات تخصصی", "۵۲+", "تولید و سفارش ۲ ماه پیاپی بالای ۵۲"),
            ("تولیدات فناوری پیشرفته (High-Tech)", "۵۰.۴", "ادامهٔ رشد پایدار"),
            ("تولید تجهیزات (Equipment)", "۵۰.۲", "در منطقهٔ رشد"),
            ("کالاهای مصرفی (Consumer Goods)", "۵۰.۰", "↑ جهش از ۴۹.۳ در نوامبر"),
            ("صنایع انرژی‌بر (Energy-Intensive)", "۴۷.۷", "↑ از ۴۷.۵ · همچنان زیر ۵۰"),
        ]
        tip3 = "نکتهٔ کلیدی: در کارخانه‌های متوسط و کوچک انعطاف قیمتی بیشتر است، اما در دارو و ماشین‌آلات تخصصی زمان تحویل (Lead Time) را زودتر قفل کنید."
        pg3 = "۰۳ / ۰۵"
    else:
        t3_l, t3_r = "SIZE SPLIT & SECTOR HEAT MAP", "NBS · 31 DEC 2026"
        h3 = "Where You Hold Leverage vs. Where Lead Times Are Tight"
        col1_t = "1. BY ENTERPRISE SIZE"
        sizes = [
            ("Large Manufacturers", "50.8", "↑ Returned to expansion (from 49.6)", "teal"),
            ("Medium Manufacturers", "48.1", "↓ Down from 49.8 · Hungry for orders", "ochre"),
            ("Small Manufacturers", "47.0", "↓ Down from 47.8 · Verify stability", "ochre"),
        ]
        col2_t = "2. BY MANUFACTURING SECTOR"
        sectors = [
            ("Food & Bev, Pharma, Specialized Equip.", "52+", "Output & orders >52 for 2nd month"),
            ("High-Tech Manufacturing", "50.4", "Steady expansion territory"),
            ("Equipment Manufacturing", "50.2", "Remains in expansion"),
            ("Consumer Goods Sector", "50.0", "↑ Up from 49.3 in Nov"),
            ("Energy-Intensive Industries", "47.7", "↑ Up from 47.5 · Still below 50"),
        ]
        tip3 = "Key insight: Mid-size factories offer more price flexibility right now—while hot >52 sectors require early slot booking before Spring Festival."
        pg3 = "03 / 05"

    size_cards = ""
    for nm, vl, nt, tn in sizes:
        c = "var(--teal-dark)" if tn == "teal" else "var(--ochre-dark)"
        bg = "var(--teal-soft)" if tn == "teal" else "var(--ochre-soft)"
        size_cards += f"""
        <div class="panel" style="padding:18px 20px;border-{'right' if fa else 'left'}:6px solid {c};">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:{'21px' if fa else '19px'};font-weight:800;">{nm}</span>
            <span class="display mono" style="font-size:36px;font-weight:800;color:{c};background:{bg};padding:2px 14px;border-radius:8px;">{vl}</span>
          </div>
          <div style="font-size:16px;color:var(--muted);font-weight:600;margin-top:6px;">{nt}</div>
        </div>
        """

    sec_rows = ""
    for nm, vl, nt in sectors:
        is_hot = ("52" in vl or "۵۲" in vl or "50" in vl or "۵۰" in vl)
        c = "var(--teal-dark)" if is_hot else "var(--ochre-dark)"
        sec_rows += f"""
        <div style="display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1px solid var(--line);">
          <div style="padding-{'left' if fa else 'right'}:12px;">
            <div style="font-size:{'18px' if fa else '17px'};font-weight:800;color:var(--ink);">{nm}</div>
            <div style="font-size:15px;color:var(--muted);font-weight:500;">{nt}</div>
          </div>
          <div class="display mono" style="font-size:28px;font-weight:800;color:{c};white-space:nowrap;">{vl}</div>
        </div>
        """

    s3 = f"""
    <div class="card">
      <div class="topbar">
        <span class="tag-pill teal">{t3_l}</span>
        <span class="mono">{t3_r}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:18px;margin:10px 0;">
        <h2 class="display" style="font-size:{'38px' if fa else '36px'};font-weight:800;line-height:1.22;">{h3}</h2>

        <div style="position:relative;height:185px;border-radius:16px;overflow:hidden;border:1.5px solid var(--line);">
          <img src="{PHOTO_LAB}" style="width:100%;height:100%;object-fit:cover;filter:contrast(1.03);" />
          <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,23,42,0.55) 0%,rgba(15,23,42,0.15) 100%);"></div>
        </div>

        <div style="display:grid;grid-template-columns:1fr 1.12fr;gap:18px;align-items:stretch;">
          <div style="display:flex;flex-direction:column;gap:12px;">
            <div style="font-size:18px;font-weight:800;color:var(--ink);">{col1_t}</div>
            {size_cards}
          </div>
          <div class="panel" style="padding:20px 22px;display:flex;flex-direction:column;justify-content:space-between;">
            <div style="font-size:18px;font-weight:800;color:var(--teal-dark);margin-bottom:4px;">{col2_t}</div>
            <div>{sec_rows}</div>
          </div>
        </div>

        <div style="background:var(--ink);color:#FFFFFF;border-radius:14px;padding:18px 22px;font-size:{'19px' if fa else '18px'};line-height:1.5;font-weight:600;">
          {tip3}
        </div>
      </div>
      {mark_footer(lang, pg3)}
    </div>
    """
    slides.append(slide_wrap(lang, 1080, 1350, s3))

    # ---- SLIDE 4: 4-STEP Q1 2027 BUYER PLAYBOOK ----
    if fa:
        t4_l, t4_r = "چک‌لیست عملیاتی خریداران · Q1 2027", "قابل ذخیره و استفادهٔ فوری"
        h4 = "۴ اقدام هوشمندانه پیش از تایید پیش‌فاکتور ژانویه"
        steps = [
            ("۰۱", "قیمت را با داده‌های رسمی محک بزنید", "وقتی شاخص مواد اولیه ۴۷.۱ و قیمت درب کارخانه ۴۵.۲ است، پیش از پذیرش هر افزایش قیمت، استعلام موازی از ۲ تا ۳ کارخانهٔ هم‌رده بگیرید."),
            ("۰۲", "تفکیک هزینهٔ مواد اولیه و ساخت بخواهید", "به‌جای قیمت کل مبهم، ریزِ قیمت مواد خام، بسته‌بندی و هزینهٔ تولید را جداگانه در پیش‌فاکتور بخواهید تا اثر افت مواد اولیه شفاف شود."),
            ("۰۳", "در بخش‌های ۵۲+ زودتر زمان تحویل ببندید", "در صنایع غذا و نوشیدنی، دارو و ماشین‌آلات تخصصی تقاضا و تولید دو ماه پیاپی بالای ۵۲ بوده است؛ پیش از تعطیلات سال نو چینی (بهمن) اسلات تولید را قفل کنید."),
            ("۰۴", "کارخانه‌های کوچک‌تر را پیش از پیش‌پرداخت راستی‌آزمایی کنید", "شاخص کارخانه‌های متوسط ۴۸.۱ و کوچک ۴۷.۰ است. پیش از واریز دیپازیت، وضعیت خط تولید، موجودی مواد و بازرسی قبل از حمل را رسمی ثبت کنید."),
        ]
        pg4 = "۰۴ / ۰۵"
    else:
        t4_l, t4_r = "Q1 2027 BUYER NEGOTIATION PLAYBOOK", "SAVE FOR JANUARY ORDERS"
        h4 = "4 Practical Moves Before You Sign Your Next China PI"
        steps = [
            ("01", "Benchmark quotes against 45.2 & 47.1", "With factory-gate prices at 45.2 and raw materials at 47.1, collect 2–3 competing quotes before accepting any January surcharge."),
            ("02", "Ask for itemized material vs. processing costs", "Replace lump-sum quotes with a clear split between raw materials, packaging, and processing so input-cost savings show up in your unit price."),
            ("03", "Lock slots early in >52 hot sectors", "Food & beverage, pharma, and specialized equipment stayed above 52 for two straight months—book production before the February Spring Festival."),
            ("04", "Verify mid/small factory stability before deposits", "Medium (48.1) and small (47.0) factories face tighter pressure. Confirm active capacity, raw-stock readiness, and pre-shipment QC before wiring deposits."),
        ]
        pg4 = "04 / 05"

    step_cards = ""
    for num, st_t, st_d in steps:
        accent = "var(--teal)" if num in ("01","03","۰۱","۰۳") else "var(--ochre)"
        step_cards += f"""
        <div class="panel" style="display:flex;gap:22px;align-items:flex-start;padding:24px 26px;border-{'right' if fa else 'left'}:7px solid {accent};">
          <div class="display mono" style="font-size:42px;font-weight:800;color:{accent};line-height:1;min-width:58px;">{num}</div>
          <div style="display:flex;flex-direction:column;gap:8px;">
            <div style="font-size:{'23px' if fa else '22px'};font-weight:800;color:var(--ink);line-height:1.25;">{st_t}</div>
            <div style="font-size:{'19px' if fa else '18px'};color:var(--muted);line-height:1.5;font-weight:500;">{st_d}</div>
          </div>
        </div>
        """

    s4 = f"""
    <div class="card">
      <div class="topbar">
        <span class="tag-pill ochre">{t4_l}</span>
        <span class="mono">{t4_r}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:18px;margin:12px 0;">
        <h2 class="display" style="font-size:{'39px' if fa else '37px'};font-weight:800;line-height:1.22;">{h4}</h2>
        <div style="display:flex;flex-direction:column;gap:16px;">{step_cards}</div>
      </div>
      {mark_footer(lang, pg4)}
    </div>
    """
    slides.append(slide_wrap(lang, 1080, 1350, s4))

    # ---- SLIDE 5: SAVE / SHARE / DM CTA ----
    if fa:
        t5_l, t5_r = "لینک‌وین تریدینگ · گوانگژو", '<span dir="ltr">LINKWIN TRADING CO., LTD.</span>'
        h5 = "پیش از سفارش ۲۰۲۷، با عدد رسمی وارد مذاکره شوید."
        p5 = "تیم LinkWin در گوانگژو کنار شماست: استعلام مستقیم از کارخانه‌های معتبر، بررسی قیمت و کیفیت قبل از ارسال، و هماهنگی حمل دریایی و هوایی."
        ctas = [
            ("سیو کن", "برای مرجع چانه‌زنی پیش از تایید پیش‌فاکتور بعدی"),
            ("بفرست", "برای مدیر خرید، شریک تجاری یا تیم تدارکاتت"),
            ("کامنت یا دایرکت بده", "اسم کالا یا صنعتت را بنویس تا وضعیت بازارش را بررسی کنیم"),
        ]
        src5 = "منابع رسمی (۳۱ دسامبر ۲۰۲۶ / ۱۰ دی ۱۴۰۵): ادارهٔ ملی آمار چین (NBS)، خبرگزاری شینهوا (english.scio.gov.cn) و چاینا دیلی (chinadaily.com.cn)."
        pg5 = "۰۵ / ۰۵"
    else:
        t5_l, t5_r = "LINKWIN TRADING · GUANGZHOU", "DIRECT CHINA SOURCING"
        h5 = "Walk Into Your Q1 2027 Quotes With Official Data."
        p5 = "LinkWin Trading in Guangzhou supports international buyers with verified factory sourcing, transparent price benchmarking, pre-shipment QC, and end-to-end freight."
        ctas = [
            ("SAVE THIS POST", "Keep these Dec 2026 NBS benchmarks handy before your next PI"),
            ("SHARE IT", "Send to your sourcing partner, buyer, or procurement team"),
            ("COMMENT OR DM", "Drop your product category and we'll share practical sourcing guidance"),
        ]
        src5 = "Official Sources (31 Dec 2026): National Bureau of Statistics of China (NBS), Xinhua via english.scio.gov.cn, and China Daily (chinadaily.com.cn)."
        pg5 = "05 / 05"

    cta_html = ""
    for i, (ct_h, ct_d) in enumerate(ctas):
        bg = "var(--teal-dark)" if i == 0 else ("var(--ink)" if i == 1 else "var(--ochre-dark)")
        cta_html += f"""
        <div class="panel" style="display:flex;align-items:center;gap:20px;padding:22px 26px;">
          <div style="background:{bg};color:#fff;padding:10px 18px;border-radius:10px;font-size:18px;font-weight:800;white-space:nowrap;min-width:190px;text-align:center;">{ct_h}</div>
          <div style="font-size:{'20px' if fa else '19px'};font-weight:600;color:var(--ink);line-height:1.4;">{ct_d}</div>
        </div>
        """

    big_sig = f'<div style="--lw-sig-h:44px;--lw-seal:#5EEAD4;--lw-ink:#FFFFFF;">{signature()}</div>'
    s5 = f"""
    <div class="card">
      <div class="topbar">
        <span class="tag-pill teal">{t5_l}</span>
        <span class="mono">{t5_r}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:22px;margin:14px 0;">
        <div style="background:var(--ink);color:#FFFFFF;border-radius:20px;padding:38px 36px;display:flex;flex-direction:column;gap:18px;border-top:7px solid var(--teal);">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            {big_sig}
            <span class="mono" style="color:var(--teal-soft);font-size:20px;font-weight:700;">linkwinco.com</span>
          </div>
          <h2 class="display" style="font-size:{'42px' if fa else '40px'};font-weight:800;line-height:1.25;color:#FFFFFF;">{h5}</h2>
          <p style="font-size:{'21px' if fa else '20px'};line-height:1.55;color:#CBD5E1;font-weight:400;">{p5}</p>
        </div>

        <div style="display:flex;flex-direction:column;gap:14px;">{cta_html}</div>

        <div style="background:var(--surface-alt);border-radius:12px;padding:16px 20px;font-size:15px;line-height:1.5;color:var(--muted);font-weight:600;">
          {src5}
        </div>
      </div>
      {mark_footer(lang, pg5)}
    </div>
    """
    slides.append(slide_wrap(lang, 1080, 1350, s5))
    return slides

def build_wechat():
    sig = f'<div style="--lw-sig-h:34px;--lw-seal:#0D9488;--lw-ink:#0F172A;">{signature()}</div>'
    html = f"""
    <div class="card" style="padding:40px 46px 34px 46px;">
      <div class="topbar">
        <span class="tag-pill teal">CHINA OFFICIAL PMI · DEC 2026</span>
        <span class="mono">31 DEC 2026 · NBS BUYER BRIEF</span>
      </div>

      <div style="display:flex;flex-direction:column;gap:22px;margin:18px 0;flex:1;justify-content:center;">
        <div style="display:grid;grid-template-columns:1.15fr 0.85fr;gap:16px;align-items:stretch;">
          <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;">
            <h1 class="display" style="font-size:40px;font-weight:800;line-height:1.12;">Factory Output Hit 51.2.<br>Factory Prices Fell to 45.2.</h1>
            <p style="font-size:18px;color:var(--muted);line-height:1.45;">Today's official NBS December 2026 data shows expanding production alongside softer input and ex-factory prices—giving Q1 2027 buyers real negotiation leverage.</p>
          </div>
          <div style="border-radius:14px;overflow:hidden;border:2px solid var(--ink);height:255px;">
            <img src="{PHOTO_ROBOT}" style="width:100%;height:100%;object-fit:cover;" />
          </div>
        </div>

        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;">
          <div class="panel" style="padding:14px 16px;border-top:5px solid var(--teal);">
            <div style="font-size:13px;font-weight:700;color:var(--teal-dark);">PRODUCTION</div>
            <div class="display mono" style="font-size:44px;font-weight:800;color:var(--teal-dark);">51.2</div>
            <div style="font-size:13px;color:var(--muted);font-weight:600;">↑ from 50.5</div>
          </div>
          <div class="panel" style="padding:14px 16px;border-top:5px solid #475569;">
            <div style="font-size:13px;font-weight:700;color:#334155;">HEADLINE PMI</div>
            <div class="display mono" style="font-size:44px;font-weight:800;color:var(--ink);">49.5</div>
            <div style="font-size:13px;color:var(--muted);font-weight:600;">↑ from 49.4</div>
          </div>
          <div class="panel" style="padding:14px 16px;border-top:5px solid var(--ochre);">
            <div style="font-size:13px;font-weight:700;color:var(--ochre-dark);">RAW MATERIALS</div>
            <div class="display mono" style="font-size:44px;font-weight:800;color:var(--ochre-dark);">47.1</div>
            <div style="font-size:13px;color:var(--muted);font-weight:600;">↓ Softer inputs</div>
          </div>
          <div class="panel" style="padding:14px 16px;border-top:5px solid var(--ochre);">
            <div style="font-size:13px;font-weight:700;color:var(--ochre-dark);">FACTORY-GATE</div>
            <div class="display mono" style="font-size:44px;font-weight:800;color:var(--ochre-dark);">45.2</div>
            <div style="font-size:13px;color:var(--muted);font-weight:600;">↓ Buyer leverage</div>
          </div>
        </div>

        <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
          <div class="panel" style="padding:18px 20px;">
            <div style="font-size:15px;font-weight:800;color:var(--teal-dark);margin-bottom:10px;">ENTERPRISE SIZE SPLIT</div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--line);font-size:17px;"><span>Large Manufacturers</span><strong class="mono" style="color:var(--teal-dark);">50.8 ↑</strong></div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--line);font-size:17px;"><span>Medium Manufacturers</span><strong class="mono" style="color:var(--ochre-dark);">48.1 ↓</strong></div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;font-size:17px;"><span>Small Manufacturers</span><strong class="mono" style="color:var(--ochre-dark);">47.0 ↓</strong></div>
          </div>
          <div class="panel" style="padding:18px 20px;">
            <div style="font-size:15px;font-weight:800;color:var(--teal-dark);margin-bottom:10px;">SECTOR HEAT CHECK</div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--line);font-size:16px;"><span>F&amp;B, Pharma, Spec. Equip.</span><strong class="mono" style="color:var(--teal-dark);">52+</strong></div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--line);font-size:16px;"><span>High-Tech / Equipment</span><strong class="mono" style="color:var(--teal-dark);">50.4 / 50.2</strong></div>
            <div style="display:flex;justify-content:space-between;padding:8px 0;font-size:16px;"><span>Consumer Goods</span><strong class="mono" style="color:var(--teal-dark);">50.0 ↑</strong></div>
          </div>
        </div>

        <div class="panel" style="padding:28px 30px;background:var(--ink);color:#FFFFFF;border:none;border-left:7px solid var(--teal);">
          <div style="font-size:16px;font-weight:800;color:var(--teal-soft);margin-bottom:12px;">4-STEP Q1 2027 BUYER PLAYBOOK (PRE-CHINESE NEW YEAR)</div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;font-size:16px;line-height:1.45;color:#E2E8F0;">
            <div><strong style="color:#5EEAD4;">01. Benchmark Quotes:</strong> Compare 2–3 suppliers against 45.2 ex-factory prices.</div>
            <div><strong style="color:#FCD34D;">02. Itemize Costs:</strong> Split raw materials (47.1) from processing fees on every PI.</div>
            <div><strong style="color:#5EEAD4;">03. Lock &gt;52 Slots Early:</strong> Book pharma, F&amp;B &amp; specialized equipment early.</div>
            <div><strong style="color:#FCD34D;">04. Verify Smaller Plants:</strong> Check mid/small plant capacity &amp; QC before deposits.</div>
          </div>
        </div>

        <div style="font-size:13.5px;color:var(--muted);font-weight:600;">
          Sources (31 Dec 2026): National Bureau of Statistics of China (NBS), Xinhua (english.scio.gov.cn), China Daily (chinadaily.com.cn).
        </div>
      </div>

      <div class="footer">
        <div style="display:flex;align-items:center;gap:12px;">{sig}</div>
        <div class="mono" style="color:var(--ink);font-weight:800;">linkwinco.com</div>
        <div class="mono">GUANGZHOU · CHINA SOURCING</div>
      </div>
    </div>
    """
    return slide_wrap("en", 1080, 1440, html)

def build_x():
    sig = f'<div style="--lw-sig-h:32px;--lw-seal:#0D9488;--lw-ink:#0F172A;">{signature()}</div>'
    html = f"""
    <div class="card" style="padding:36px 46px 30px 46px;">
      <div class="topbar">
        <span class="tag-pill teal">CHINA OFFICIAL NBS PMI · DEC 2026</span>
        <span class="mono">31 DEC 2026 · Q1 BUYER BRIEFING</span>
      </div>

      <div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:28px;margin:16px 0;flex:1;align-items:stretch;">
        <div style="display:flex;flex-direction:column;justify-content:space-between;gap:16px;">
          <div>
            <h1 class="display" style="font-size:44px;font-weight:800;line-height:1.12;margin-bottom:10px;">Factory Output Hit 51.2.<br>Factory-Gate Prices Fell to 45.2.</h1>
            <p style="font-size:19px;color:var(--muted);line-height:1.45;">Official Dec 2026 NBS data shows faster production alongside falling input &amp; ex-factory prices—giving Q1 importers negotiation leverage before Chinese New Year.</p>
          </div>

          <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
            <div class="panel" style="padding:18px 20px;border-top:6px solid var(--teal);">
              <div style="font-size:15px;font-weight:700;color:var(--teal-dark);">PRODUCTION SUB-INDEX</div>
              <div class="display mono" style="font-size:60px;font-weight:800;color:var(--teal-dark);line-height:1.05;">51.2</div>
              <div style="font-size:15px;color:var(--muted);font-weight:600;">↑ +0.7 pts · Expanding</div>
            </div>
            <div class="panel" style="padding:18px 20px;border-top:6px solid var(--ochre);">
              <div style="font-size:15px;font-weight:700;color:var(--ochre-dark);">FACTORY-GATE PRICES</div>
              <div class="display mono" style="font-size:60px;font-weight:800;color:var(--ochre-dark);line-height:1.05;">45.2</div>
              <div style="font-size:15px;color:var(--muted);font-weight:600;">↓ Raw materials: 47.1</div>
            </div>
          </div>

          <div style="position:relative;height:180px;border-radius:14px;overflow:hidden;border:2px solid var(--ink);">
            <img src="{PHOTO_ROBOT}" style="width:100%;height:100%;object-fit:cover;" />
            <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,23,42,0.72) 0%,rgba(15,23,42,0.12) 100%);"></div>
            <div style="position:absolute;bottom:16px;left:20px;color:#fff;font-size:17px;font-weight:700;">Headline PMI 49.5 ↑ · New Orders 49.3 · High-Tech 50.4 · Equipment 50.2</div>
          </div>
        </div>

        <div style="display:flex;flex-direction:column;justify-content:space-between;gap:16px;">
          <div class="panel" style="padding:20px 24px;">
            <div style="font-size:16px;font-weight:800;color:var(--teal-dark);margin-bottom:10px;">ENTERPRISE SIZE SPLIT (EXPANSION = 50.0)</div>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;text-align:center;">
              <div style="background:var(--teal-soft);padding:14px 10px;border-radius:12px;">
                <div style="font-size:14px;font-weight:700;color:var(--teal-dark);">LARGE</div>
                <div class="display mono" style="font-size:38px;font-weight:800;color:var(--teal-dark);">50.8</div>
                <div style="font-size:13px;font-weight:600;color:var(--ink);">↑ Expanding</div>
              </div>
              <div style="background:var(--ochre-soft);padding:14px 10px;border-radius:12px;">
                <div style="font-size:14px;font-weight:700;color:var(--ochre-dark);">MEDIUM</div>
                <div class="display mono" style="font-size:38px;font-weight:800;color:var(--ochre-dark);">48.1</div>
                <div style="font-size:13px;font-weight:600;color:var(--ink);">↓ Open slots</div>
              </div>
              <div style="background:var(--ochre-soft);padding:14px 10px;border-radius:12px;">
                <div style="font-size:14px;font-weight:700;color:var(--ochre-dark);">SMALL</div>
                <div class="display mono" style="font-size:38px;font-weight:800;color:var(--ochre-dark);">47.0</div>
                <div style="font-size:13px;font-weight:600;color:var(--ink);">↓ Verify QC</div>
              </div>
            </div>
          </div>

          <div class="panel" style="padding:22px 26px;background:var(--ink);color:#FFFFFF;border:none;border-left:7px solid var(--teal);flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px;">
            <div style="font-size:16px;font-weight:800;color:var(--teal-soft);">4-STEP Q1 2027 SOURCING PLAYBOOK</div>
            <div style="font-size:17px;line-height:1.5;color:#E2E8F0;">
              <div style="margin-bottom:8px;"><strong style="color:#5EEAD4;">01.</strong> Benchmark quotes against 45.2 ex-factory &amp; 47.1 input prices.</div>
              <div style="margin-bottom:8px;"><strong style="color:#FCD34D;">02.</strong> Request itemized material vs. processing breakdowns on every PI.</div>
              <div style="margin-bottom:8px;"><strong style="color:#5EEAD4;">03.</strong> Lock lead times early in &gt;52 sectors (F&amp;B, pharma, specialized equip.).</div>
              <div><strong style="color:#FCD34D;">04.</strong> Audit mid/small factory readiness &amp; QC before wiring deposits.</div>
            </div>
          </div>

          <div style="font-size:13.5px;color:var(--muted);font-weight:600;">
            Sources (31 Dec 2026): National Bureau of Statistics of China (NBS) · Xinhua (english.scio.gov.cn) · China Daily.
          </div>
        </div>
      </div>

      <div class="footer">
        <div style="display:flex;align-items:center;gap:12px;">{sig}</div>
        <div class="mono" style="color:var(--ink);font-weight:800;">linkwinco.com</div>
        <div class="mono">GUANGZHOU · DIRECT CHINA SOURCING</div>
      </div>
    </div>
    """
    return slide_wrap("en", 1600, 900, html)

def main():
    tasks = []
    for lang in ("fa", "en"):
        slides = build_carousel(lang)
        for i, html in enumerate(slides, 1):
            hp = os.path.join(BASE, lang, f"slide-0{i}.html")
            pp = os.path.join(BASE, lang, f"slide-0{i}.png")
            with open(hp, "w", encoding="utf-8") as f:
                f.write(html)
            tasks.append((hp, pp, 1080, 1350))

    wx_hp = os.path.join(BASE, "wechat", "wechat-moments-en.html")
    wx_pp = os.path.join(BASE, "wechat", "wechat-moments-en.png")
    with open(wx_hp, "w", encoding="utf-8") as f:
        f.write(build_wechat())
    tasks.append((wx_hp, wx_pp, 1080, 1440))

    x_hp = os.path.join(BASE, "x", "x-post-en.html")
    x_pp = os.path.join(BASE, "x", "x-post-en.png")
    with open(x_hp, "w", encoding="utf-8") as f:
        f.write(build_x())
    tasks.append((x_hp, x_pp, 1600, 900))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu"])
        for hp, pp, w, h in tasks:
            page = browser.new_page(viewport={"width": w, "height": h, "device_scale_factor": 1})
            page.goto(f"file://{hp}", wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            overflow = page.evaluate("() => ({ sw: document.documentElement.scrollWidth, sh: document.documentElement.scrollHeight, w: window.innerWidth, h: window.innerHeight })")
            page.screenshot(path=pp, full_page=False)
            page.close()
            print(f"OK {os.path.relpath(pp, BASE)} | {overflow}")
        browser.close()

if __name__ == "__main__":
    main()
