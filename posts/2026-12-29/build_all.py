#!/usr/bin/env python3
"""2026-12-29 shared-topic visual suite — Cobalt Blueprint & Silver Glass:
- @linkwinco_fa Persian Carousel (5 slides, 1080x1350 PNG)
- @linkwinco_en English Carousel (5 slides, 1080x1350 PNG)
- WeChat Moments single-image English card (1080x1440 PNG)
- X (Twitter) single-image English card (1600x900 PNG)

Topic: GACC Announcement No. 167/2026 (effective 1 Jan 2027 / ۱۱ دی ۱۴۰۵)
"""
import os, sys
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

BASE = os.path.join(ROOT, "posts/2026-12-29")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
PHOTO_REL = "../../../photos/antwerp-twilight-gantry-cranes-trougnouf.jpg"
FONTS_REL = "../../../fonts"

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

def common_css(lang="en", w=1080, h=1350):
    fa = (lang == "fa")
    return f"""
    @font-face {{ font-family: 'Vazirmatn'; src: url('{FONTS_REL}/vazirmatn-arabic-400-normal.woff2') format('woff2'); font-weight: 400; }}
    @font-face {{ font-family: 'Vazirmatn'; src: url('{FONTS_REL}/vazirmatn-arabic-600-normal.woff2') format('woff2'); font-weight: 600; }}
    @font-face {{ font-family: 'Vazirmatn'; src: url('{FONTS_REL}/vazirmatn-arabic-800-normal.woff2') format('woff2'); font-weight: 800; }}
    @font-face {{ font-family: 'Vazirmatn'; src: url('{FONTS_REL}/vazirmatn-arabic-900-normal.woff2') format('woff2'); font-weight: 900; }}
    @font-face {{ font-family: 'Space Grotesk'; src: url('{FONTS_REL}/lib/space-grotesk-latin-500-normal.woff2') format('woff2'); font-weight: 500; }}
    @font-face {{ font-family: 'Space Grotesk'; src: url('{FONTS_REL}/lib/space-grotesk-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
    @font-face {{ font-family: 'Inter'; src: url('{FONTS_REL}/inter-latin-400-normal.woff2') format('woff2'); font-weight: 400; }}
    @font-face {{ font-family: 'Inter'; src: url('{FONTS_REL}/inter-latin-500-normal.woff2') format('woff2'); font-weight: 500; }}
    @font-face {{ font-family: 'Inter'; src: url('{FONTS_REL}/inter-latin-600-normal.woff2') format('woff2'); font-weight: 600; }}
    @font-face {{ font-family: 'Inter'; src: url('{FONTS_REL}/inter-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
    @font-face {{ font-family: 'IBM Plex Mono'; src: url('{FONTS_REL}/lib/ibm-plex-mono-latin-400-normal.woff2') format('woff2'); font-weight: 400; }}
    @font-face {{ font-family: 'IBM Plex Mono'; src: url('{FONTS_REL}/lib/ibm-plex-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500; }}
    @font-face {{ font-family: 'IBM Plex Mono'; src: url('{FONTS_REL}/lib/ibm-plex-mono-latin-600-normal.woff2') format('woff2'); font-weight: 600; }}

    :root {{
      --cobalt-deep: #071A36;
      --cobalt-mid: #0E3B75;
      --cobalt-soft: #164E94;
      --glacier: #FFFFFF;
      --ice: #EEF4FB;
      --ice-2: #E2ECF8;
      --platinum: #C7D8EB;
      --ink: #09182D;
      --ink-muted: #425B78;
      --cyan-dark: #0284C7;
      --cyan-light: #38BDF8;
      --amber: #EAB308;
      --amber-soft: #F59E0B;
      --lw-sig-h: 44px;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: {w}px; height: {h}px; overflow: hidden;
      font-family: {'"Vazirmatn", sans-serif' if fa else '"Inter", sans-serif'};
      direction: {'rtl' if fa else 'ltr'};
      letter-spacing: 0 !important;
      -webkit-font-smoothing: antialiased;
      color: var(--ink);
      background: var(--glacier);
    }}
    .display {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"Space Grotesk", sans-serif'};
      {'letter-spacing: 0;' if fa else 'letter-spacing: -0.025em;'}
    }}
    .mono {{
      font-family: {'"Vazirmatn", sans-serif' if fa else '"IBM Plex Mono", monospace'};
      {'letter-spacing: 0;' if fa else 'letter-spacing: 0.04em;'}
    }}
    .latin-mono {{
      font-family: 'IBM Plex Mono', monospace;
      direction: ltr;
      unicode-bidi: isolate;
      letter-spacing: 0.04em;
    }}
    .grid-overlay {{
      background-image:
        linear-gradient(rgba(56, 189, 248, 0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56, 189, 248, 0.07) 1px, transparent 1px);
      background-size: 48px 48px;
    }}
    .footer-bar {{
      display: flex; align-items: center; justify-content: space-between;
      padding: 0 64px; height: 86px; width: 100%;
    }}
    .page-pill {{
      font-size: 19px; font-weight: 600; padding: 7px 18px; border-radius: 999px;
    }}
    {MARK_CSS}
    """

def wrap_html(lang, w, h, body_html, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang=='fa' else 'ltr'}">
<head><meta charset="utf-8"><style>{common_css(lang, w, h)}{extra_css}</style></head>
<body>{body_html}</body></html>"""

# ==================== CONTENT DATA ====================
DATA = {
  "fa": {
    "s1_tag": "اطلاعیه شماره ۱۶۷ گمرک چین  ·  اجرا از ۱۱ دی ۱۴۰۵",
    "s1_title": "بازبینی سخت‌گیرانه‌تر اسناد گمرکی در چین از ابتدای ۲۰۲۷",
    "s1_sub": "بر اساس اطلاعیه ۱۶۷ اداره کل گمرک چین (GACC)، ترخیص‌کاران پیش از ثبت اظهارنامه موظف به بررسی دقیق هم‌خوانی تمام اسناد بار هستند.",
    "s1_pill1": "تاریخ صدور: ۱۰ آذر ۱۴۰۵",
    "s1_pill2": "لازم‌الاجرا: ۱۱ دی ۱۴۰۵ (۱ ژانویه ۲۰۲۷)",
    "s1_swipe": "ورق بزنید ← چک‌لیست ۶ بندی",

    "s2_kicker": "اصل قانونی · اطلاعیه ۱۶۷ / ۲۰۲۶",
    "s2_title": "الزام به بررسی معقول پیش از اظهار گمرکی",
    "s2_cn": "单单相符 · 单证相符",
    "s2_cn_sub": "انطباق کامل سند با سند و سند با گواهی",
    "s2_cards": [
      ("۰۱", "راستی‌آزمایی و تکمیل اطلاعات", "شرکت‌های ترخیص‌کار در چین باید بر اساس اصل دقت معقول، صحت، اعتبار و کامل بودن اطلاعات ارائه‌شده از سوی فرستنده یا گیرنده کالا را پیش از ثبت اظهارنامه بررسی کنند."),
      ("۰۲", "احراز اصالت وکالت ترخیص", "پیش از پذیرش نمایندگی، بررسی واقعی بودن رابطه وکالت میان صاحب کالا و ترخیص‌کار الزامی است تا زنجیره مسئولیت کاملاً شفاف باشد."),
      ("۰۳", "ارائه مستندات بررسی به گمرک", "در صورت درخواست گمرک چین، ترخیص‌کار باید اسناد و مدارکی را ارائه کند که نشان دهد بررسی معقول را پیش از اظهار به‌درستی انجام داده است.")
    ],

    "s3_kicker": "ماده ۴ اطلاعیه ۱۶۷ گمرک چین",
    "s3_title": "۶ محور الزامی در بررسی اسناد پیش از ترخیص",
    "s3_items": [
      ("۰۱", "شرح کالا، تعداد، وزن و مشخصات", "تطابق دقیق نام کالا، تعداد کارتن/واحد، وزن خالص و ناخالص و مدل فنی در قرارداد، فاکتور، بارنامه و لیست بسته‌بندی."),
      ("۰۲", "کد تعرفه (HS) و رده نظارتی", "بررسی صحت کد HS و الزامات نظارتی؛ در صورت مغایرت، ترخیص‌کار موظف است پیش از ثبت با صاحب کالا تأییدیه بگیرد."),
      ("۰۳", "معقول بودن قیمت اظهاری", "اگر ارزش اظهاری به‌وضوح غیرعادی باشد، ترخیص‌کار باید مستندات قیمتی یا توضیح منطقی و قابل استناد درخواست کند."),
      ("۰۴", "مجوزها و گواهی‌های بازرسی", "کنترل کامل مجوزهای صادرات/واردات و گواهی‌های بازرسی و قرنطینه مرتبط با نوع کالا پیش از ارسال اظهارنامه."),
      ("۰۵", "گواهی مبدأ و اسناد پشتیبان", "بررسی اصالت و تطابق گواهی مبدأ و مدارک مرتبط در مواردی که تعرفه ترجیحی یا الزام مبدأ اعمال می‌شود."),
      ("۰۶", "انسجام منطقی تمام فیلدها", "نبود هرگونه تناقض منطقی میان فیلدهای اظهارنامه و اسناد ضمیمه (مثلاً تعداد کارتن در پکینگ‌لیست و تعداد بطری در فاکتور).")
    ],

    "s4_kicker": "ماده ۶ · مدیریت ریسک و سرعت ترخیص",
    "s4_title": "چه چیزهایی باعث توقف بار می‌شود — و راه‌حل چیست؟",
    "s4_bad_hdr": "خطاهای پرریسک (ماده ۶)",
    "s4_bad": [
      "اختلاف میان تعداد کارتن در پکینگ‌لیست و تعداد واحد کالا در فاکتور تجاری.",
      "نوشتن شرح کلی مانند «مواد غذایی» به‌جای نام دقیق، مدل و مشخصات فنی کالا.",
      "اعلام ارزش غیرعادی بدون قرارداد یا مستندات قیمتی پشتیبان.",
      "پیامد قانونی: جریمه اداری مطابق مقررات گمرکی و تعدیل رتبه اعتباری گمرکی."
    ],
    "s4_good_hdr": "روش حرفه‌ای خریداران",
    "s4_good": [
      "ارسال فقط «یک نسخه نهایی و هم‌خوان» از فاکتور، پکینگ‌لیست و قرارداد پیش از تحویل بار.",
      "تفکیک شفاف وزن خالص (Net)، وزن ناخالص (Gross) و حجم (CBM) در همه اسناد.",
      "تأیید نهایی کد HS و مشخصات مدل کالا با تأمین‌کننده پیش از رزرو حمل.",
      "تعیین یک فرد پاسخ‌گو برای استعلام‌های فوری ترخیص‌کار در روزهای شلوغ پایان سال."
    ],

    "s5_kicker": "چک‌لیست عملی لینک‌وین",
    "s5_title": "۴ کنترل نهایی پیش از تحویل بار در چین",
    "s5_steps": [
      ("۱", "قفل کردن یک بسته سند نهایی (فاکتور، پکینگ‌لیست، قرارداد)"),
      ("۲", "تطبیق عددبه‌عدد تعداد کارتن، تعداد واحد، وزن خالص و ناخالص"),
      ("۳", "حذف شرح‌های کلی و درج دقیق مدل، مشخصات و کد HS تأییدشده"),
      ("۴", "معرفی مسئول پاسخ‌گویی سریع به استعلام ترخیص‌کار پیش از بارگیری")
    ],
    "s5_cta": "این چک‌لیست را ذخیره کنید، برای تیم بازرگانی بفرستید و برای هماهنگی خرید و ترخیص مطمئن از چین به ما دایرکت بدهید."
  },

  "en": {
    "s1_tag": "GACC ANNOUNCEMENT 167/2026  ·  EFFECTIVE 1 JAN 2027",
    "s1_title": "China Customs Brokers Face Stricter Pre-Filing Checks",
    "s1_sub": "Under GACC Announcement No. 167/2026, customs declaration firms in China must verify full document consistency before submitting any filing.",
    "s1_pill1": "Issued: 1 Dec 2026",
    "s1_pill2": "Effective: 1 Jan 2027",
    "s1_swipe": "Swipe for the 6-point checklist →",

    "s2_kicker": "STATUTORY MANDATE · GACC 167/2026",
    "s2_title": "Mandatory Reasonable Review Before Every Filing",
    "s2_cn": "单单相符 · 单证相符",
    "s2_cn_sub": "Strict Document-to-Document & Document-to-Certificate Consistency",
    "s2_cards": [
      ("01", "Truthfulness, Validity & Completeness", "Acting on reasonable prudence, Chinese customs brokers must review client-supplied facts for accuracy, validity, and completeness before lodging declarations."),
      ("02", "Pre-Entrustment Agency Verification", "Before accepting a mandate, brokers must verify the authenticity of the customs agency relationship with the shipper or consignee."),
      ("03", "Audit Trail Ready on Request", "Brokers must retain and submit supporting records to Customs on demand to demonstrate that reasonable review was properly performed.")
    ],

    "s3_kicker": "ARTICLE 4 · SIX MANDATORY REVIEW AREAS",
    "s3_title": "What Your China Broker Must Cross-Check",
    "s3_items": [
      ("01", "Description, Qty, Weight & Specs", "Exact match of product name, carton/unit count, net & gross weight, and model/specs across contract, invoice, B/L, and packing list."),
      ("02", "HS Code & Regulatory Category", "Tariff classification and supervision conditions — if discrepancies appear, the broker must obtain confirmation from the commissioning party."),
      ("03", "Declared Price Reasonableness", "Where declared pricing appears clearly abnormal, brokers must request supporting price documentation or a reasonable explanation."),
      ("04", "Licenses & Inspection Certificates", "Verification of all required import/export licenses and inspection or quarantine certificates tied to the commodity."),
      ("05", "Certificate of Origin", "Validation of Certificates of Origin and supporting origin documentation wherever applicable."),
      ("06", "Cross-Document Logical Consistency", "Zero contradictions across declaration fields and attachments (e.g., carton count on packing list matching invoiced units).")
    ],

    "s4_kicker": "ARTICLE 6 · COMPLIANCE IMPACT & READINESS",
    "s4_title": "What Triggers Delays — And How Buyers Stay Clear",
    "s4_bad_hdr": "HIGH-RISK GAPS (ARTICLE 6)",
    "s4_bad": [
      "Carton counts on the packing list that don't reconcile with invoiced unit quantities.",
      "Generic descriptions like 'food products' instead of exact item names and specs.",
      "Clearly abnormal declared values without supporting contracts or pricing records.",
      "Article 6 impact: administrative penalties under PRC customs rules and credit-rating adjustments."
    ],
    "s4_good_hdr": "BUYER-READY STANDARD",
    "s4_good": [
      "Send ONE final, locked document pack (invoice, packing list, contract) before collection.",
      "Clearly separate Net Weight, Gross Weight, and Volume (CBM) across every sheet.",
      "Confirm final HS code and model specifications with your supplier before booking.",
      "Assign one responsive contact to answer broker queries during year-end closures."
    ],

    "s5_kicker": "LINKWIN PRE-SHIPMENT SIGN-OFF",
    "s5_title": "4 Final Checks Before Cargo Handover in China",
    "s5_steps": [
      ("1", "Lock one single final set: Commercial Invoice, Packing List & Contract"),
      ("2", "Reconcile carton count, unit count, net weight, gross weight & CBM"),
      ("3", "Replace generic wording with exact specs, model & confirmed HS code"),
      ("4", "Designate a rapid-response contact for any customs broker query")
    ],
    "s5_cta": "Save this checklist, share it with your sourcing team, and DM us for compliant sourcing & export coordination from China."
  }
}

def render_slide_1(lang):
    d = DATA[lang]
    extra = """
    .hero { position: relative; width: 1080px; height: 1350px; overflow: hidden; background: var(--cobalt-deep); display: flex; flex-direction: column; justify-content: space-between; }
    .hero-bg {
      position: absolute; inset: 0;
      background: url('""" + PHOTO_REL + """') center 52%/cover no-repeat;
      filter: saturate(1.15) contrast(1.08) brightness(0.62) hue-rotate(-14deg);
      transform: scale(1.03);
    }
    .hero-grad {
      position: absolute; inset: 0;
      background:
        linear-gradient(180deg, rgba(7,26,54,0.88) 0%, rgba(7,26,54,0.42) 38%, rgba(7,26,54,0.78) 72%, rgba(7,26,54,0.96) 100%),
        radial-gradient(circle at 80% 18%, rgba(56,189,248,0.22), transparent 52%);
    }
    .hero-content { position: relative; z-index: 2; padding: 64px 68px 0 68px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
    .top-bar { display: flex; align-items: center; justify-content: space-between; gap: 16px; }
    .glass-tag {
      background: rgba(255,255,255,0.11); backdrop-filter: blur(14px);
      border: 1px solid rgba(199,216,235,0.32); border-radius: 999px;
      padding: 12px 24px; color: #F8FAFC; font-size: 20px; font-weight: 600;
      display: inline-flex; align-items: center; gap: 12px;
    }
    .dot-amber { width: 10px; height: 10px; border-radius: 50%; background: var(--amber); box-shadow: 0 0 12px rgba(234,179,8,0.8); flex-shrink: 0; }
    .slide-num { color: rgba(248,250,252,0.78); font-size: 20px; font-weight: 600; }
    .hero-main { margin-top: auto; margin-bottom: 44px; }
    .accent-rule { width: 92px; height: 5px; background: linear-gradient(90deg, var(--cyan-light), var(--amber)); border-radius: 3px; margin-bottom: 28px; }
    .hero-h1 { color: #FFFFFF; font-size: """ + ("68px" if lang=="fa" else "66px") + """; font-weight: """ + ("900" if lang=="fa" else "700") + """; line-height: """ + ("1.22" if lang=="fa" else "1.08") + """; margin-bottom: 26px; text-shadow: 0 6px 28px rgba(4,12,28,0.55); }
    .hero-sub { color: #DCE9F7; font-size: """ + ("28px" if lang=="fa" else "26px") + """; font-weight: 400; line-height: 1.55; max-width: 900px; margin-bottom: 34px; }
    .meta-row { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }
    .meta-pill {
      background: rgba(14,59,117,0.68); border: 1px solid rgba(56,189,248,0.38);
      color: #F8FAFC; padding: 11px 22px; border-radius: 10px; font-size: 20px; font-weight: 600;
    }
    .meta-pill.amber { background: rgba(234,179,8,0.16); border-color: rgba(234,179,8,0.55); color: #FEF08A; }
    .hero-foot {
      position: relative; z-index: 2;
      background: rgba(7,26,54,0.82); backdrop-filter: blur(12px);
      border-top: 1px solid rgba(199,216,235,0.22);
      --lw-seal: #38BDF8; --lw-ink: #F8FAFC; --lw-sig-h: 42px;
    }
    .swipe-txt { color: #BAE6FD; font-size: 21px; font-weight: 600; }
    """
    body = f"""
    <div class="hero">
      <div class="hero-bg"></div>
      <div class="hero-grad grid-overlay"></div>
      <div class="hero-content">
        <div class="top-bar">
          <div class="glass-tag"><span class="dot-amber"></span><span>{d['s1_tag']}</span></div>
          <div class="slide-num latin-mono">01 / 05</div>
        </div>
        <div class="hero-main">
          <div class="accent-rule"></div>
          <h1 class="display hero-h1">{d['s1_title']}</h1>
          <p class="hero-sub">{d['s1_sub']}</p>
          <div class="meta-row">
            <div class="meta-pill">{d['s1_pill1']}</div>
            <div class="meta-pill amber">{d['s1_pill2']}</div>
          </div>
        </div>
      </div>
      <div class="footer-bar hero-foot">
        {signature()}
        <div class="swipe-txt">{d['s1_swipe']}</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

def render_slide_2(lang):
    d = DATA[lang]
    extra = """
    .s2 { width: 1080px; height: 1350px; display: flex; flex-direction: column; background: var(--glacier); }
    .s2-top {
      position: relative; overflow: hidden;
      height: 500px; background: linear-gradient(135deg, #071A36 0%, #0E3B75 100%);
      padding: 58px 68px 50px 68px; display: flex; flex-direction: column; justify-content: space-between;
      --lw-echo: #38BDF8; --lw-echo-op: 0.06;
    }
    .kicker { color: var(--cyan-light); font-size: 20px; font-weight: 600; letter-spacing: """ + ("0" if lang=="fa" else "0.08em") + """; }
    .s2-h1 { color: #FFFFFF; font-size: """ + ("54px" if lang=="fa" else "52px") + """; font-weight: """ + ("800" if lang=="fa" else "700") + """; line-height: 1.18; max-width: 880px; }
    .cn-box {
      display: inline-flex; align-items: center; gap: 22px; align-self: flex-start;
      background: rgba(255,255,255,0.09); border: 1px solid rgba(56,189,248,0.38);
      border-radius: 14px; padding: 16px 26px;
    }
    .cn-chars { color: #FEF08A; font-size: 30px; font-weight: 700; font-family: 'Noto Sans CJK SC', 'Inter', sans-serif; direction: ltr; white-space: nowrap; flex-shrink: 0; }
    .cn-desc { color: #E2ECF8; font-size: 22px; font-weight: 500; }
    .s2-body { flex: 1; padding: 48px 68px 24px 68px; display: flex; flex-direction: column; gap: 24px; justify-content: center; }
    .m-card {
      background: var(--ice); border: 1px solid var(--platinum);
      border-""" + ("right" if lang=="fa" else "left") + """: 6px solid var(--cyan-dark);
      border-radius: 16px; padding: 28px 32px; display: flex; align-items: flex-start; gap: 26px;
    }
    .m-num {
      font-size: 32px; font-weight: 800; color: var(--cobalt-mid);
      background: #FFFFFF; border: 1px solid var(--platinum);
      width: 68px; height: 68px; border-radius: 14px; flex-shrink: 0;
      display: flex; align-items: center; justify-content: center;
    }
    .m-title { font-size: 27px; font-weight: 800; color: var(--cobalt-deep); margin-bottom: 8px; }
    .m-text { font-size: 22px; line-height: 1.55; color: var(--ink-muted); }
    .s2-foot { border-top: 1px solid var(--platinum); background: #FFFFFF; --lw-seal: #0E3B75; --lw-ink: #071A36; --lw-sig-h: 40px; }
    .s2-page { background: var(--ice); color: var(--cobalt-mid); border: 1px solid var(--platinum); }
    """
    cards_html = chr(10).join(
        f"""<div class="m-card">
          <div class="m-num mono">{num}</div>
          <div><div class="m-title display">{title}</div><div class="m-text">{txt}</div></div>
        </div>""" for num, title, txt in d["s2_cards"]
    )
    body = f"""
    <div class="s2">
      <div class="s2-top grid-overlay">
        {echo("left" if lang=="fa" else "right")}
        <div class="kicker">{d['s2_kicker']}</div>
        <h2 class="display s2-h1">{d['s2_title']}</h2>
        <div class="cn-box">
          <span class="cn-chars">{d['s2_cn']}</span>
          <span class="cn-desc">{d['s2_cn_sub']}</span>
        </div>
      </div>
      <div class="s2-body">{cards_html}</div>
      <div class="footer-bar s2-foot">
        {signature()}
        <div class="page-pill s2-page latin-mono">02 / 05</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

def render_slide_3(lang):
    d = DATA[lang]
    extra = """
    .s3 { width: 1080px; height: 1350px; display: flex; flex-direction: column; background: var(--ice); }
    .s3-hdr { padding: 56px 64px 32px 64px; display: flex; flex-direction: column; gap: 14px; }
    .s3-kicker {
      display: inline-flex; align-self: flex-start;
      background: var(--cobalt-deep); color: var(--cyan-light);
      padding: 8px 20px; border-radius: 8px; font-size: 19px; font-weight: 600;
    }
    .s3-h1 { color: var(--cobalt-deep); font-size: """ + ("48px" if lang=="fa" else "48px") + """; font-weight: """ + ("900" if lang=="fa" else "700") + """; line-height: 1.18; }
    .bento {
      flex: 1; padding: 8px 64px 28px 64px;
      display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr);
      gap: 22px;
    }
    .b-card {
      background: #FFFFFF; border: 1px solid var(--platinum); border-radius: 18px;
      padding: 26px 28px; display: flex; flex-direction: column; justify-content: flex-start;
      box-shadow: 0 8px 24px rgba(7,26,54,0.05);
    }
    .b-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px; }
    .b-badge {
      background: var(--ice-2); color: var(--cyan-dark); border: 1px solid var(--platinum);
      font-size: 20px; font-weight: 700; padding: 5px 14px; border-radius: 8px;
    }
    .b-dot { width: 10px; height: 10px; border-radius: 50%; background: var(--cobalt-mid); opacity: 0.25; }
    .b-title { font-size: """ + ("24px" if lang=="fa" else "23px") + """; font-weight: 800; color: var(--cobalt-deep); line-height: 1.3; margin-bottom: 10px; }
    .b-txt { font-size: """ + ("19.5px" if lang=="fa" else "19px") + """; line-height: 1.5; color: var(--ink-muted); }
    .s3-foot { border-top: 1px solid var(--platinum); background: #FFFFFF; --lw-seal: #0E3B75; --lw-ink: #071A36; --lw-sig-h: 40px; }
    .s3-page { background: var(--ice); color: var(--cobalt-mid); border: 1px solid var(--platinum); }
    """
    cards = chr(10).join(
        f"""<div class="b-card">
          <div class="b-top"><span class="b-badge mono">{num}</span><span class="b-dot"></span></div>
          <div class="b-title display">{title}</div>
          <div class="b-txt">{txt}</div>
        </div>""" for num, title, txt in d["s3_items"]
    )
    body = f"""
    <div class="s3">
      <div class="s3-hdr">
        <div class="s3-kicker">{d['s3_kicker']}</div>
        <h2 class="display s3-h1">{d['s3_title']}</h2>
      </div>
      <div class="bento">{cards}</div>
      <div class="footer-bar s3-foot">
        {signature()}
        <div class="page-pill s3-page latin-mono">03 / 05</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

def render_slide_4(lang):
    d = DATA[lang]
    extra = """
    .s4 { width: 1080px; height: 1350px; display: flex; flex-direction: column; background: var(--cobalt-deep); color: #F8FAFC; }
    .s4-hdr { padding: 58px 64px 34px 64px; }
    .s4-kicker { color: var(--amber); font-size: 20px; font-weight: 600; margin-bottom: 14px; }
    .s4-h1 { color: #FFFFFF; font-size: """ + ("48px" if lang=="fa" else "47px") + """; font-weight: """ + ("900" if lang=="fa" else "700") + """; line-height: 1.2; }
    .cols { flex: 1; padding: 8px 64px 36px 64px; display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
    .col-box {
      border-radius: 20px; padding: 32px 30px; display: flex; flex-direction: column; gap: 20px;
      backdrop-filter: blur(12px);
    }
    .col-bad { background: rgba(245, 158, 11, 0.09); border: 1px solid rgba(245, 158, 11, 0.42); }
    .col-good { background: rgba(56, 189, 248, 0.10); border: 1px solid rgba(56, 189, 248, 0.45); }
    .col-hdr {
      font-size: 23px; font-weight: 800; padding-bottom: 16px;
      border-bottom: 1px solid rgba(255,255,255,0.16); display: flex; align-items: center; gap: 12px;
    }
    .col-bad .col-hdr { color: #FDE047; }
    .col-good .col-hdr { color: #7DD3FC; }
    .col-list { list-style: none; display: flex; flex-direction: column; gap: 22px; flex: 1; justify-content: space-around; }
    .col-item { display: flex; align-items: flex-start; gap: 14px; font-size: """ + ("22px" if lang=="fa" else "21.5px") + """; line-height: 1.55; color: #E2ECF8; }
    .ic {
      width: 30px; height: 30px; border-radius: 8px; flex-shrink: 0; margin-top: 4px;
      display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 18px;
    }
    .ic-bad { background: rgba(245,158,11,0.22); color: #FDE047; }
    .ic-good { background: rgba(56,189,248,0.22); color: #7DD3FC; }
    .s4-foot { border-top: 1px solid rgba(199,216,235,0.18); background: rgba(7,26,54,0.9); --lw-seal: #38BDF8; --lw-ink: #F8FAFC; --lw-sig-h: 40px; }
    .s4-page { background: rgba(255,255,255,0.1); color: #E2ECF8; border: 1px solid rgba(199,216,235,0.25); }
    """
    bad_li = chr(10).join(f'<li class="col-item"><span class="ic ic-bad">!</span><span>{x}</span></li>' for x in d["s4_bad"])
    good_li = chr(10).join(f'<li class="col-item"><span class="ic ic-good">✓</span><span>{x}</span></li>' for x in d["s4_good"])
    body = f"""
    <div class="s4 grid-overlay">
      <div class="s4-hdr">
        <div class="s4-kicker">{d['s4_kicker']}</div>
        <h2 class="display s4-h1">{d['s4_title']}</h2>
      </div>
      <div class="cols">
        <div class="col-box col-bad">
          <div class="col-hdr display">{d['s4_bad_hdr']}</div>
          <ul class="col-list">{bad_li}</ul>
        </div>
        <div class="col-box col-good">
          <div class="col-hdr display">{d['s4_good_hdr']}</div>
          <ul class="col-list">{good_li}</ul>
        </div>
      </div>
      <div class="footer-bar s4-foot">
        {signature()}
        <div class="page-pill s4-page latin-mono">04 / 05</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

def render_slide_5(lang):
    d = DATA[lang]
    extra = """
    .s5 { position: relative; width: 1080px; height: 1350px; display: flex; flex-direction: column; background: var(--cobalt-deep); overflow: hidden; }
    .s5-bg {
      position: absolute; top: 0; left: 0; right: 0; height: 470px;
      background: url('""" + PHOTO_REL + """') center 45%/cover no-repeat;
      filter: saturate(1.1) brightness(0.45) hue-rotate(-14deg);
    }
    .s5-grad {
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(7,26,54,0.68) 0%, rgba(7,26,54,0.96) 36%, #071A36 100%);
    }
    .s5-wrap { position: relative; z-index: 2; flex: 1; padding: 62px 64px 28px 64px; display: flex; flex-direction: column; justify-content: space-between; }
    .s5-kicker { color: var(--cyan-light); font-size: 20px; font-weight: 600; margin-bottom: 14px; }
    .s5-h1 { color: #FFFFFF; font-size: """ + ("52px" if lang=="fa" else "50px") + """; font-weight: """ + ("900" if lang=="fa" else "700") + """; line-height: 1.18; }
    .card-white {
      background: #FFFFFF; border-radius: 22px; padding: 36px 38px;
      box-shadow: 0 24px 60px rgba(3,10,24,0.45);
      display: flex; flex-direction: column; gap: 20px; margin: 28px 0;
    }
    .step-row {
      display: flex; align-items: center; gap: 22px;
      background: var(--ice); border: 1px solid var(--platinum); border-radius: 14px;
      padding: 20px 24px;
    }
    .step-n {
      width: 48px; height: 48px; border-radius: 12px; background: var(--cobalt-mid); color: #FFFFFF;
      font-size: 24px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    }
    .step-t { font-size: """ + ("23px" if lang=="fa" else "22px") + """; font-weight: 700; color: var(--cobalt-deep); line-height: 1.4; }
    .cta-box {
      background: rgba(56,189,248,0.12); border: 1px solid rgba(56,189,248,0.42);
      border-radius: 16px; padding: 24px 28px; display: flex; flex-direction: column; gap: 14px;
    }
    .cta-p { color: #E2ECF8; font-size: """ + ("22px" if lang=="fa" else "21px") + """; line-height: 1.55; }
    .cta-url { color: #FEF08A; font-size: 24px; font-weight: 700; }
    .s5-foot { position: relative; z-index: 2; border-top: 1px solid rgba(199,216,235,0.2); background: rgba(7,26,54,0.92); --lw-seal: #38BDF8; --lw-ink: #F8FAFC; --lw-sig-h: 42px; }
    .s5-page { background: rgba(255,255,255,0.1); color: #E2ECF8; border: 1px solid rgba(199,216,235,0.25); }
    """
    steps = chr(10).join(
        f'<div class="step-row"><div class="step-n mono">{n}</div><div class="step-t">{t}</div></div>'
        for n, t in d["s5_steps"]
    )
    body = f"""
    <div class="s5">
      <div class="s5-bg"></div>
      <div class="s5-grad grid-overlay"></div>
      <div class="s5-wrap">
        <div>
          <div class="s5-kicker">{d['s5_kicker']}</div>
          <h2 class="display s5-h1">{d['s5_title']}</h2>
        </div>
        <div class="card-white">{steps}</div>
        <div class="cta-box">
          <div class="cta-p">{d['s5_cta']}</div>
          <div class="cta-url latin-mono">linkwinco.com</div>
        </div>
      </div>
      <div class="footer-bar s5-foot">
        {signature()}
        <div class="page-pill s5-page latin-mono">05 / 05</div>
      </div>
    </div>
    """
    return wrap_html(lang, 1080, 1350, body, extra)

def render_wechat_en():
    d = DATA["en"]
    extra = """
    .wc { width: 1080px; height: 1440px; display: flex; flex-direction: column; background: var(--ice); }
    .wc-hero {
      position: relative; height: 390px; background: var(--cobalt-deep); overflow: hidden;
      padding: 46px 56px; display: flex; flex-direction: column; justify-content: space-between;
    }
    .wc-bg {
      position: absolute; inset: 0;
      background: url('""" + PHOTO_REL + """') center 48%/cover no-repeat;
      filter: saturate(1.1) brightness(0.42) hue-rotate(-14deg);
    }
    .wc-grad {
      position: absolute; inset: 0;
      background: linear-gradient(135deg, rgba(7,26,54,0.92) 0%, rgba(14,59,117,0.78) 100%);
    }
    .wc-hc { position: relative; z-index: 2; display: flex; flex-direction: column; gap: 16px; }
    .wc-tag {
      align-self: flex-start; background: rgba(234,179,8,0.18); border: 1px solid rgba(234,179,8,0.55);
      color: #FEF08A; font-size: 18px; font-weight: 600; padding: 8px 18px; border-radius: 999px;
    }
    .wc-h1 { color: #FFFFFF; font-size: 48px; font-weight: 700; line-height: 1.12; }
    .wc-sub { color: #DCE9F7; font-size: 21px; line-height: 1.45; }
    .wc-body { flex: 1; padding: 30px 56px 24px 56px; display: flex; flex-direction: column; gap: 22px; }
    .wc-sec-lbl { color: var(--cobalt-mid); font-size: 18px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; }
    .wc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; flex: 1; }
    .wc-card {
      background: #FFFFFF; border: 1px solid var(--platinum); border-radius: 14px;
      padding: 18px 20px; display: flex; flex-direction: column; gap: 6px;
    }
    .wc-c-top { display: flex; align-items: center; gap: 10px; }
    .wc-c-num { background: var(--cobalt-deep); color: var(--cyan-light); font-size: 16px; font-weight: 700; padding: 3px 9px; border-radius: 6px; }
    .wc-c-title { font-size: 20px; font-weight: 700; color: var(--cobalt-deep); }
    .wc-c-txt { font-size: 17px; line-height: 1.42; color: var(--ink-muted); }
    .wc-action {
      background: var(--cobalt-deep); color: #F8FAFC; border-radius: 16px;
      padding: 22px 28px; display: flex; align-items: center; justify-content: space-between; gap: 24px;
    }
    .wc-act-t { font-size: 20px; font-weight: 600; line-height: 1.45; color: #E2ECF8; }
    .wc-act-t strong { color: #FEF08A; }
    .wc-foot { background: #FFFFFF; border-top: 1px solid var(--platinum); height: 82px; padding: 0 56px; display: flex; align-items: center; justify-content: space-between; --lw-seal: #0E3B75; --lw-ink: #071A36; --lw-sig-h: 38px; }
    .wc-url { color: var(--cobalt-mid); font-size: 20px; font-weight: 700; }
    """
    cards = chr(10).join(
        f"""<div class="wc-card">
          <div class="wc-c-top"><span class="wc-c-num latin-mono">{num}</span><span class="wc-c-title display">{title}</span></div>
          <div class="wc-c-txt">{txt}</div>
        </div>""" for num, title, txt in d["s3_items"]
    )
    body = f"""
    <div class="wc">
      <div class="wc-hero">
        <div class="wc-bg"></div>
        <div class="wc-grad grid-overlay"></div>
        <div class="wc-hc">
          <div class="wc-tag latin-mono">GACC ANNOUNCEMENT 167/2026 · EFFECTIVE 1 JAN 2027</div>
          <h1 class="display wc-h1">China Customs Broker Pre-Filing Checks</h1>
          <p class="wc-sub">Mandatory reasonable review (单单相符 · 单证相符) before filing any customs declaration in China. Align your documents before cargo collection.</p>
        </div>
      </div>
      <div class="wc-body">
        <div class="wc-sec-lbl latin-mono">ARTICLE 4 — 6 MANDATORY REVIEW AREAS</div>
        <div class="wc-grid">{cards}</div>
        <div class="wc-action">
          <div class="wc-act-t"><strong>Buyer Takeaway:</strong> Lock ONE final consistent Invoice, Packing List &amp; Contract (exact unit/carton count, net/gross weight, HS code, specs &amp; value) before cargo handover.</div>
        </div>
      </div>
      <div class="wc-foot">
        {signature()}
        <div class="wc-url latin-mono">linkwinco.com</div>
      </div>
    </div>
    """
    return wrap_html("en", 1080, 1440, body, extra)

def render_x_en():
    d = DATA["en"]
    extra = """
    .xcard { width: 1600px; height: 900px; display: grid; grid-template-columns: 650px 1fr; background: #FFFFFF; }
    .x-left {
      position: relative; background: var(--cobalt-deep); overflow: hidden;
      padding: 52px 50px; display: flex; flex-direction: column; justify-content: space-between;
    }
    .x-bg {
      position: absolute; inset: 0;
      background: url('""" + PHOTO_REL + """') center 52%/cover no-repeat;
      filter: saturate(1.15) brightness(0.46) hue-rotate(-14deg);
    }
    .x-grad {
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(7,26,54,0.88) 0%, rgba(7,26,54,0.68) 45%, rgba(7,26,54,0.96) 100%);
    }
    .x-lc { position: relative; z-index: 2; display: flex; flex-direction: column; height: 100%; justify-content: space-between; }
    .x-pill {
      align-self: flex-start; background: rgba(234,179,8,0.18); border: 1px solid rgba(234,179,8,0.55);
      color: #FEF08A; font-size: 17px; font-weight: 600; padding: 8px 18px; border-radius: 999px;
    }
    .x-h1 { color: #FFFFFF; font-size: 52px; font-weight: 700; line-height: 1.08; margin: 22px 0 18px 0; }
    .x-sub { color: #DCE9F7; font-size: 21px; line-height: 1.5; }
    .x-cn { color: var(--cyan-light); font-size: 22px; font-weight: 700; margin-top: 22px; }
    .x-sig { --lw-seal: #38BDF8; --lw-ink: #F8FAFC; --lw-sig-h: 38px; padding-top: 20px; border-top: 1px solid rgba(199,216,235,0.22); }
    .x-right { background: var(--ice); padding: 44px 48px; display: flex; flex-direction: column; justify-content: space-between; }
    .x-rhdr { display: flex; align-items: center; justify-content: space-between; margin-bottom: 18px; }
    .x-rlbl { color: var(--cobalt-mid); font-size: 18px; font-weight: 700; }
    .x-rdate { background: var(--cobalt-deep); color: #FFFFFF; font-size: 16px; font-weight: 600; padding: 6px 14px; border-radius: 6px; }
    .x-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; flex: 1; }
    .x-item {
      background: #FFFFFF; border: 1px solid var(--platinum); border-radius: 14px;
      padding: 18px 20px; display: flex; flex-direction: column; gap: 6px;
    }
    .x-it-top { display: flex; align-items: center; gap: 10px; }
    .x-it-n { background: var(--ice-2); color: var(--cyan-dark); font-size: 16px; font-weight: 700; padding: 3px 9px; border-radius: 6px; }
    .x-it-t { font-size: 19px; font-weight: 700; color: var(--cobalt-deep); }
    .x-it-p { font-size: 16px; line-height: 1.42; color: var(--ink-muted); }
    .x-bar {
      margin-top: 18px; background: var(--cobalt-deep); color: #E2ECF8; border-radius: 12px;
      padding: 16px 22px; display: flex; align-items: center; justify-content: space-between; font-size: 18px;
    }
    .x-bar strong { color: #FEF08A; }
    """
    items = chr(10).join(
        f"""<div class="x-item">
          <div class="x-it-top"><span class="x-it-n latin-mono">{num}</span><span class="x-it-t display">{title}</span></div>
          <div class="x-it-p">{txt}</div>
        </div>""" for num, title, txt in d["s3_items"]
    )
    body = f"""
    <div class="xcard">
      <div class="x-left">
        <div class="x-bg"></div>
        <div class="x-grad grid-overlay"></div>
        <div class="x-lc">
          <div>
            <div class="x-pill latin-mono">GACC ANNOUNCEMENT 167/2026</div>
            <h1 class="display x-h1">China Customs Broker Checks Tighten Jan 1</h1>
            <p class="x-sub">Customs declaration enterprises in China must verify document-to-document consistency before filing.</p>
            <div class="x-cn">单单相符 · 单证相符</div>
          </div>
          <div class="x-sig">{signature()}</div>
        </div>
      </div>
      <div class="x-right">
        <div class="x-rhdr">
          <span class="x-rlbl latin-mono">ARTICLE 4 · 6 MANDATORY REVIEW AREAS</span>
          <span class="x-rdate latin-mono">EFFECTIVE 1 JAN 2027</span>
        </div>
        <div class="x-grid">{items}</div>
        <div class="x-bar">
          <span><strong>Action:</strong> Send ONE final, reconciled Invoice, Packing List &amp; Contract before cargo pickup.</span>
          <span class="latin-mono" style="color:#7DD3FC;font-weight:700;">linkwinco.com</span>
        </div>
      </div>
    </div>
    """
    return wrap_html("en", 1600, 900, body, extra)

def main():
    jobs = []
    for lang in ("fa", "en"):
        for idx, fn in enumerate([render_slide_1, render_slide_2, render_slide_3, render_slide_4, render_slide_5], 1):
            html_path = os.path.join(BASE, lang, f"slide-0{idx}.html")
            png_path = os.path.join(BASE, lang, f"slide-0{idx}.png")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(fn(lang))
            jobs.append((html_path, png_path, 1080, 1350))

    wc_html = os.path.join(BASE, "wechat", "wechat-moments-en.html")
    wc_png = os.path.join(BASE, "wechat", "wechat-moments-en.png")
    with open(wc_html, "w", encoding="utf-8") as f:
        f.write(render_wechat_en())
    jobs.append((wc_html, wc_png, 1080, 1440))

    x_html = os.path.join(BASE, "x", "x-post-en.html")
    x_png = os.path.join(BASE, "x", "x-post-en.png")
    with open(x_html, "w", encoding="utf-8") as f:
        f.write(render_x_en())
    jobs.append((x_html, x_png, 1600, 900))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        for html_path, png_path, w, h in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.goto("file://" + html_path, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            res = page.evaluate(CHECK_JS)
            page.screenshot(path=png_path, type="png")
            page.close()
            status = "OK" if (not res["bad"] and not res["fonts"] and not res["imgs"]) else f"WARN {res}"
            print(f"{os.path.relpath(png_path, BASE)} ({w}x{h}) -> {status}")
        browser.close()

if __name__ == "__main__":
    main()
