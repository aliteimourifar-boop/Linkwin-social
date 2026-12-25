#!/usr/bin/env python3
"""Build 2026-12-25 Persian (@linkwinco_fa) and English (@linkwinco_en) carousels."""
import os, sys

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo
import render as renderer

OUT_FA = os.path.join(ROOT, "posts/2026-12-25/fa/carousel")
OUT_EN = os.path.join(ROOT, "posts/2026-12-25/en/carousel")
os.makedirs(OUT_FA, exist_ok=True)
os.makedirs(OUT_EN, exist_ok=True)

REL = "../../../.."

# ==============================================================================
# 1. PERSIAN CAROUSEL (@linkwinco_fa) — "Jade & Warm Ivory"
# Topic: 6 Weeks to Chinese New Year 2027 (5-13 Feb 2027 / 16-24 Bahman 1405)
# ==============================================================================
FA_CSS = f"""
<link rel="stylesheet" href="{REL}/brand/brand.css">
<style>
{MARK_CSS}
:root{{
  --bg:#F7F3EA; --jade:#14362E; --pine:#0E2721; --rust:#B84A39;
  --gold:#C6923A; --cream:#EFE8D9; --ink:#132620; --muted:#4E635B;
  --line:rgba(20,54,46,.14);
  --lw-seal:#AC3E33; --lw-ink:rgba(20,54,46,.88); --lw-sig-h:52px;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:var(--bg);color:var(--ink);font-family:'LWVazir','LWInter',sans-serif;position:relative;letter-spacing:0}}
.ltr{{direction:ltr;unicode-bidi:isolate;font-family:'LWInter',sans-serif}}
.wrap{{position:relative;width:1080px;height:1350px;padding:54px 62px 46px;display:flex;flex-direction:column;justify-content:space-between}}
.topbar{{display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid var(--line);padding-bottom:18px}}
.ktag{{display:inline-flex;align-items:center;gap:10px;font-size:21px;font-weight:700;color:var(--jade)}}
.ktag::before{{content:'';width:11px;height:11px;border-radius:2px;background:var(--rust);display:inline-block}}
.meta{{display:flex;align-items:center;gap:14px;font-size:19px;font-weight:600;color:var(--muted)}}
.pill{{background:var(--jade);color:#F7F3EA;padding:5px 15px;border-radius:999px;font-size:18px;font-weight:700}}
.foot{{display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid var(--line);padding-top:18px;gap:20px}}
.foot-r{{text-align:left;direction:ltr}}
.foot-r .url{{font-size:22px;font-weight:700;color:var(--jade);font-family:'LWInter',sans-serif}}
.foot-r .src{{font-size:15.5px;color:var(--muted);margin-top:3px;font-family:'LWVazir','LWInter',sans-serif;direction:rtl;text-align:left}}

/* Cover Slide 1 */
body.cover{{background:var(--pine);color:#F7F3EA;--lw-seal:#F7F3EA;--lw-ink:rgba(247,243,234,.92)}}
.cover-bg{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:center 42%;filter:saturate(.85) contrast(1.06) brightness(.52)}}
.cover-grad{{position:absolute;inset:0;background:linear-gradient(180deg, rgba(14,39,33,.82) 0%, rgba(14,39,33,.48) 38%, rgba(14,39,33,.92) 74%, rgba(14,39,33,.98) 100%)}}
.cover .topbar{{border-bottom-color:rgba(247,243,234,.22)}}
.cover .ktag{{color:#F7F3EA}}
.cover .ktag::before{{background:#E59A3C}}
.cover .meta{{color:rgba(247,243,234,.82)}}
.cover .pill{{background:var(--rust);color:#FFF}}
.cover-mid{{margin-top:auto;margin-bottom:34px;display:flex;flex-direction:column;gap:26px}}
.badge-row{{display:flex;gap:14px;flex-wrap:wrap}}
.badge{{background:rgba(247,243,234,.14);border:1px solid rgba(247,243,234,.32);color:#F7F3EA;padding:9px 20px;border-radius:10px;font-size:21px;font-weight:700;backdrop-filter:blur(6px)}}
.badge.accent{{background:rgba(184,74,57,.88);border-color:rgba(255,210,190,.4)}}
.cover h1{{font-size:66px;font-weight:900;line-height:1.25;color:#FFF;text-shadow:0 4px 24px rgba(0,0,0,.35)}}
.cover .sub{{font-size:29px;font-weight:500;line-height:1.55;color:rgba(247,243,234,.92);max-width:920px}}
.swipe{{display:inline-flex;align-items:center;gap:12px;background:#F7F3EA;color:var(--pine);padding:14px 26px;border-radius:12px;font-size:22px;font-weight:800;align-self:flex-start}}
.cover .foot{{border-top-color:rgba(247,243,234,.22)}}
.cover .foot-r .url{{color:#F7F3EA}}
.cover .foot-r .src{{color:rgba(247,243,234,.75)}}

/* Content slides */
.sh-kicker{{font-size:20px;font-weight:800;color:var(--rust);margin-top:18px;margin-bottom:8px}}
.sh{{font-size:44px;font-weight:900;line-height:1.28;color:var(--jade);margin-bottom:14px}}
.lead{{font-size:24px;line-height:1.6;color:var(--muted);margin-bottom:24px}}

.hero-box{{background:var(--jade);color:#F7F3EA;border-radius:20px;padding:34px 36px;margin-bottom:24px;position:relative;overflow:hidden}}
.hero-box::after{{content:'';position:absolute;left:0;top:0;bottom:0;width:10px;background:var(--gold)}}
.hero-l{{font-size:21px;font-weight:700;color:#E5B763;margin-bottom:10px}}
.hero-v{{font-size:52px;font-weight:900;line-height:1.2;color:#FFF;margin-bottom:10px}}
.hero-sub{{font-size:23px;line-height:1.5;color:rgba(247,243,234,.9)}}

.two-up{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-bottom:24px}}
.mini{{background:#FFF;border:1.5px solid var(--line);border-radius:18px;padding:26px 28px}}
.mini-l{{font-size:19px;font-weight:800;color:var(--rust);margin-bottom:10px}}
.mini-v{{font-size:30px;font-weight:900;color:var(--jade);margin-bottom:10px;line-height:1.3}}
.mini-p{{font-size:21px;line-height:1.6;color:var(--muted)}}

.note-bar{{background:var(--cream);border-right:6px solid var(--rust);border-radius:14px;padding:22px 26px;font-size:22px;line-height:1.6;color:var(--ink)}}
.note-bar strong{{color:var(--jade)}}

.list-cards{{display:flex;flex-direction:column;gap:20px;margin-bottom:18px}}
.lcard{{background:#FFF;border:1.5px solid var(--line);border-radius:18px;padding:26px 28px;display:flex;gap:22px;align-items:flex-start}}
.lnum{{width:60px;height:60px;border-radius:14px;background:var(--jade);color:#F7F3EA;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center;flex-shrink:0}}
.lcard.alt .lnum{{background:var(--rust)}}
.lcard.gold .lnum{{background:var(--gold);color:#132620}}
.lbody h3{{font-size:27px;font-weight:800;color:var(--jade);margin-bottom:8px}}
.lbody p{{font-size:21.5px;line-height:1.62;color:var(--muted)}}

.steps{{display:flex;flex-direction:column;gap:16px;margin-bottom:18px}}
.step{{background:#FFF;border:1.5px solid var(--line);border-right:7px solid var(--jade);border-radius:16px;padding:20px 26px;display:flex;gap:18px;align-items:center}}
.step:nth-child(2){{border-right-color:var(--rust)}}
.step:nth-child(3){{border-right-color:var(--gold)}}
.step:nth-child(4){{border-right-color:#266A5B}}
.snum{{font-size:32px;font-weight:900;color:var(--jade);min-width:44px}}
.stxt h3{{font-size:25px;font-weight:800;color:var(--ink);margin-bottom:5px}}
.stxt p{{font-size:20.5px;line-height:1.55;color:var(--muted)}}

/* CTA Slide 5 */
.cta-band{{height:270px;border-radius:20px;overflow:hidden;position:relative;margin-top:16px;margin-bottom:24px}}
.cta-band img{{width:100%;height:100%;object-fit:cover;object-position:center 46%;filter:brightness(.72) contrast(1.06)}}
.cta-band .ov{{position:absolute;inset:0;background:linear-gradient(90deg, rgba(14,39,33,.82), rgba(14,39,33,.28));display:flex;align-items:flex-end;padding:28px 32px}}
.cta-band .ov-t{{color:#FFF;font-size:36px;font-weight:900;line-height:1.3}}
.cta-panel{{background:var(--jade);color:#F7F3EA;border-radius:22px;padding:34px 36px;display:flex;flex-direction:column;gap:18px;position:relative;overflow:hidden}}
.cta-row{{display:flex;align-items:center;gap:16px;background:rgba(247,243,234,.1);border:1px solid rgba(247,243,234,.2);border-radius:14px;padding:18px 22px}}
.cta-tag{{background:var(--gold);color:#132620;font-size:20px;font-weight:900;padding:6px 16px;border-radius:8px;min-width:120px;text-align:center}}
.cta-row:nth-child(2) .cta-tag{{background:var(--rust);color:#FFF}}
.cta-row:nth-child(3) .cta-tag{{background:#F7F3EA;color:var(--jade)}}
.cta-desc{{font-size:22px;font-weight:600;line-height:1.45;color:#FFF}}
.cta-url{{margin-top:8px;display:flex;justify-content:space-between;align-items:center;padding-top:14px;border-top:1px solid rgba(247,243,234,.22)}}
.cta-url .u{{font-size:30px;font-weight:800;color:#E5B763;font-family:'LWInter',sans-serif;direction:ltr}}
.cta-url .t{{font-size:20px;color:rgba(247,243,234,.85)}}
.echo-wrap{{position:absolute;left:-24px;bottom:-28px;opacity:.14;pointer-events:none}}
</style>
"""

fa_slides = [
  # Slide 1
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body class="cover">
    <img class="cover-bg" src="{REL}/photos/tianjin-port-container-terminal-2011.jpg" alt="">
    <div class="cover-grad"></div>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">تقویم واردات از چین · ۴ دی ۱۴۰۵</div>
        <div class="meta"><span>اسلاید ۱ از ۵</span><span class="pill">سال نو چینی ۲۰۲۷</span></div>
      </div>
      <div class="cover-mid">
        <div class="badge-row">
          <div class="badge accent">۶ هفته تا تعطیلات رسمی</div>
          <div class="badge">۱۶ تا ۲۴ بهمن ۱۴۰۵</div>
        </div>
        <h1>۶ هفته تا سال نو چینی؛ سفارش و حملتان را بسته‌اید؟</h1>
        <p class="sub">تعطیلات رسمی چین ۹ روز است، اما در عمل کارخانه‌ها، بازرسی کالا و فضای کشتی خیلی زودتر از بهمن قفل می‌شوند.</p>
        <div class="swipe">ورق بزنید: تاریخ‌های رسمی و چک‌لیست همین هفته ←</div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">منبع: اطلاعیه شماره ۱۰ شورای دولتی چین (۵ نوامبر ۲۰۲۶)</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 2
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">تاریخ‌های رسمی ۲۰۲۷</div>
        <div class="meta"><span>اسلاید ۲ از ۵</span><span class="pill">۲ / ۵</span></div>
      </div>
      <div>
        <div class="sh-kicker">اطلاعیه رسمی شورای دولتی چین</div>
        <h1 class="sh">تقویم قطعی تعطیلات سال نو چینی ۱۴۰۵</h1>
        <p class="lead">بر اساس اطلاعیه شماره ۱۰ دفتر کل شورای دولتی چین (۵ نوامبر ۲۰۲۶)، بازه تعطیلات عید بهار ۲۰۲۷ به‌طور رسمی اعلام شده است.</p>
        <div class="hero-box">
          <div class="hero-l">بازه رسمی تعطیلات عمومی در چین</div>
          <div class="hero-v">۱۶ تا ۲۴ بهمن ۱۴۰۵</div>
          <div class="hero-sub">جمعه ۵ فوریه تا شنبه ۱۳ فوریه ۲۰۲۷ — ۹ روز متوالی تعطیل رسمی</div>
        </div>
        <div class="two-up">
          <div class="mini">
            <div class="mini-l">روزهای کاری جبرانی</div>
            <div class="mini-v">۱۱ و ۲۵ بهمن</div>
            <div class="mini-p">یکشنبه ۳۱ ژانویه و یکشنبه ۱۴ فوریه ۲۰۲۷ روز کاری رسمی در چین اعلام شده‌اند.</div>
          </div>
          <div class="mini">
            <div class="mini-l">واقعیت خطوط تولید</div>
            <div class="mini-v">۱ تا ۲ هفته زودتر</div>
            <div class="mini-p">بسیاری از کارخانه‌ها با سفر کارگران زودتر تولید را می‌بندند و پس از تعطیلات تدریجی برمی‌گردند.</div>
          </div>
        </div>
        <div class="note-bar"><strong>نکته کلیدی برای واردکنندگان:</strong> تحویل کارخانه یا ورود کانتینر به بندر را هرگز به هفته اول بهمن موکول نکنید؛ مبنای برنامه‌ریزی باید آخرین روز بارگیری کارخانه باشد.</div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">منبع: دفتر کل شورای دولتی چین (gov.cn) · بررسی ۴ دی ۱۴۰۵</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 3
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">گلوگاه‌های دی‌ماه</div>
        <div class="meta"><span>اسلاید ۳ از ۵</span><span class="pill">۳ / ۵</span></div>
      </div>
      <div>
        <div class="sh-kicker">کجا زودتر قفل می‌شود؟</div>
        <h1 class="sh">۳ گلوگاه پیش از تعطیلات که بار را عقب می‌اندازد</h1>
        <p class="lead">حتی اگر کالای شما آماده باشد، ازدحام پیش از سال نو چینی این سه مرحله را یکی پس از دیگری تنگ می‌کند.</p>
        <div class="list-cards">
          <div class="lcard">
            <div class="lnum">۰۱</div>
            <div class="lbody">
              <h3>تولید و بازرسی پیش از حمل (PSI)</h3>
              <p>وقت تیم‌های بازرسی و کنترل کیفیت از اواسط دی پر می‌شود. اگر کالا نیاز به اصلاح داشته باشد، بدون حاشیه زمانی بار به کشتی قبل از تعطیلات نمی‌رسد.</p>
            </div>
          </div>
          <div class="lcard alt">
            <div class="lnum">۰۲</div>
            <div class="lbody">
              <h3>حمل داخلی و انبارهای صادراتی</h3>
              <p>کامیون‌های حمل کانتینر و انبارهای تجمیع در گوانگژو، شنژن، ییوو و نینگبو در هفته‌های پایانی دی با ترافیک شدید و افزایش کرایه محلی روبه‌رو می‌شوند.</p>
            </div>
          </div>
          <div class="lcard gold">
            <div class="lnum">۰۳</div>
            <div class="lbody">
              <h3>ظرفیت کشتی و کات‌آف بندر (CY / SI / VGM)</h3>
              <p>فضای کشتی‌های نیمه دوم دی سریع تکمیل می‌شود و جا ماندن از کات‌آف تحویل کانتینر یا ارسال مدارک، بار را تا پس از تعطیلات به تعویق می‌اندازد.</p>
            </div>
          </div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">عملیات صادرات، بازرسی و حمل دریایی از چین</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 4
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">اقدام فوری این هفته</div>
        <div class="meta"><span>اسلاید ۴ از ۵</span><span class="pill">۴ / ۵</span></div>
      </div>
      <div>
        <div class="sh-kicker">چک‌لیست عملی واردکنندگان</div>
        <h1 class="sh">۴ کاری که همین هفته باید قطعی کنید</h1>
        <p class="lead">برای اینکه بار زمستانه شما در بندر یا کارخانه نماند، این چهار مورد را پیش از شروع ژانویه ببندید:</p>
        <div class="steps">
          <div class="step">
            <div class="snum">۱</div>
            <div class="stxt">
              <h3>تاریخ قطعی کارخانه را مکتوب بگیرید</h3>
              <p>آخرین روز تولید، آخرین روز بارگیری و تاریخ دقیق شروع به کار پس از تعطیلات را مکتوب تایید کنید.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">۲</div>
            <div class="stxt">
              <h3>۵ تا ۷ روز برای بازرسی و اصلاح بگذارید</h3>
              <p>بازرسی کالا (PSI) را پیش از تسویه حساب نهایی و حداقل یک هفته قبل از کات‌آف بندر رزرو کنید.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">۳</div>
            <div class="stxt">
              <h3>فضای حمل را زودتر بوک کنید</h3>
              <p>چه بار خرده (LCL) و چه کانتینر کامل (FCL) دارید، برنامه حرکت دی‌ماه را همین هفته با فورواردر قطعی کنید.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">۴</div>
            <div class="stxt">
              <h3>اسناد صادراتی را جلوتر چک کنید</h3>
              <p>پیش‌فاکتور، پکینگ لیست و کد تعرفه (HS Code) را پیش از رسیدن به بندر نهایی کنید تا گمرک صادراتی معطل نشود.</p>
            </div>
          </div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">چک‌لیست خرید و حمل پیش از عید بهار ۲۰۲۷</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 5
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">جمع‌بندی و اقدام</div>
        <div class="meta"><span>اسلاید ۵ از ۵</span><span class="pill">۵ / ۵</span></div>
      </div>
      <div>
        <div class="cta-band">
          <img src="{REL}/photos/tianjin-port-container-terminal-2011.jpg" alt="">
          <div class="ov"><div class="ov-t">برنامه خرید، بازرسی و حمل از چین را پیش از تعطیلات قطعی کنید</div></div>
        </div>
        <div class="cta-panel">
          <div class="cta-row">
            <div class="cta-tag">سیو کن</div>
            <div class="cta-desc">این تقویم را برای برنامه‌ریزی سفارش و بارگیری زمستانه ذخیره کنید.</div>
          </div>
          <div class="cta-row">
            <div class="cta-tag">بفرست</div>
            <div class="cta-desc">برای شریک تجاری، همکار خرید یا ترخیص‌کارتان بفرستید تا غافلگیر نشود.</div>
          </div>
          <div class="cta-row">
            <div class="cta-tag">کامنت / دایرکت</div>
            <div class="cta-desc">بندر بارگیری یا نوع کالایتان را بنویسید تا زمان‌بندی مناسب را بررسی کنیم.</div>
          </div>
          <div class="cta-url">
            <div class="t">خرید، بازرسی کالا و حمل از چین</div>
            <div class="u">linkwinco.com</div>
          </div>
          <div class="echo-wrap">{echo(210)}</div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">عکس: بندر کانتینری تیانجین (Arrorro · CC BY-SA 3.0)</div>
        </div>
      </div>
    </div>
  </body></html>""",
]

# ==============================================================================
# 2. ENGLISH CAROUSEL (@linkwinco_en) — "Precision Blueprint"
# Topic: Before You Wire the 70% Balance: AQL 2.5 Pre-Shipment Inspection (ISO 2859-1)
# ==============================================================================
EN_CSS = f"""
<link rel="stylesheet" href="{REL}/brand/brand.css">
<style>
{MARK_CSS}
:root{{
  --bg:#F4F7FA; --ink:#0F172A; --slate:#1E293B; --teal:#0F766E;
  --cyan:#14B8A6; --amber:#C27803; --seal:#AC3E33; --muted:#475569;
  --line:rgba(15,23,42,.12);
  --lw-seal:#AC3E33; --lw-ink:rgba(15,23,42,.88); --lw-sig-h:52px;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:var(--bg);color:var(--ink);font-family:'LWInter',sans-serif;position:relative}}
.serif{{font-family:'Playfair Display',Georgia,serif}}
.wrap{{position:relative;width:1080px;height:1350px;padding:54px 62px 46px;display:flex;flex-direction:column;justify-content:space-between}}
.topbar{{display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid var(--line);padding-bottom:18px}}
.ktag{{display:inline-flex;align-items:center;gap:10px;font-size:19px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--teal)}}
.ktag::before{{content:'';width:10px;height:10px;border-radius:2px;background:var(--seal);display:inline-block}}
.meta{{display:flex;align-items:center;gap:12px;font-size:18px;font-weight:600;color:var(--muted)}}
.pill{{background:var(--ink);color:#F8FAFC;padding:5px 14px;border-radius:999px;font-size:17px;font-weight:700}}
.foot{{display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid var(--line);padding-top:18px;gap:20px}}
.foot-r{{text-align:right}}
.foot-r .url{{font-size:21px;font-weight:700;color:var(--ink)}}
.foot-r .src{{font-size:15px;color:var(--muted);margin-top:3px}}

/* Cover Slide 1 */
body.cover{{background:#0B1220;color:#F8FAFC;--lw-seal:#F8FAFC;--lw-ink:rgba(248,250,252,.92)}}
.cover-bg{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:center;filter:saturate(.78) contrast(1.08) brightness(.46)}}
.cover-grad{{position:absolute;inset:0;background:linear-gradient(180deg, rgba(11,18,32,.84) 0%, rgba(11,18,32,.45) 38%, rgba(11,18,32,.93) 74%, rgba(11,18,32,.98) 100%)}}
.cover .topbar{{border-bottom-color:rgba(248,250,252,.2)}}
.cover .ktag{{color:#5EEAD4}}
.cover .ktag::before{{background:#F59E0B}}
.cover .meta{{color:rgba(248,250,252,.8)}}
.cover .pill{{background:var(--seal);color:#FFF}}
.cover-mid{{margin-top:auto;margin-bottom:34px;display:flex;flex-direction:column;gap:24px}}
.badge-row{{display:flex;gap:12px;flex-wrap:wrap}}
.badge{{background:rgba(248,250,252,.12);border:1px solid rgba(248,250,252,.28);color:#F8FAFC;padding:8px 18px;border-radius:8px;font-size:19px;font-weight:700;letter-spacing:.03em}}
.badge.accent{{background:rgba(15,118,110,.9);border-color:rgba(94,234,212,.45)}}
.cover h1{{font-size:66px;font-weight:800;line-height:1.12;color:#FFF}}
.cover .sub{{font-size:27px;line-height:1.5;color:rgba(248,250,252,.9);max-width:920px}}
.swipe{{display:inline-flex;align-items:center;gap:10px;background:#F8FAFC;color:#0F172A;padding:14px 24px;border-radius:10px;font-size:20px;font-weight:800;align-self:flex-start}}
.cover .foot{{border-top-color:rgba(248,250,252,.2)}}
.cover .foot-r .url{{color:#F8FAFC}}
.cover .foot-r .src{{color:rgba(248,250,252,.72)}}

/* Content Slides */
.sh-kicker{{font-size:18px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--teal);margin-top:16px;margin-bottom:8px}}
.sh{{font-size:46px;font-weight:800;line-height:1.16;color:var(--ink);margin-bottom:14px}}
.lead{{font-size:22.5px;line-height:1.55;color:var(--muted);margin-bottom:22px}}

.hero-box{{background:var(--ink);color:#F8FAFC;border-radius:18px;padding:30px 34px;margin-bottom:22px;border-left:8px solid var(--cyan)}}
.hero-l{{font-size:18px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#5EEAD4;margin-bottom:8px}}
.hero-v{{font-size:42px;font-weight:800;line-height:1.2;color:#FFF;margin-bottom:8px}}
.hero-sub{{font-size:21px;line-height:1.5;color:rgba(248,250,252,.86)}}

.three-up{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-bottom:22px}}
.tier{{background:#FFF;border:1.5px solid var(--line);border-top:6px solid var(--seal);border-radius:16px;padding:22px 20px}}
.tier.major{{border-top-color:var(--amber)}}
.tier.minor{{border-top-color:var(--teal)}}
.tier-l{{font-size:17px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:var(--seal);margin-bottom:8px}}
.tier.major .tier-l{{color:var(--amber)}}
.tier.minor .tier-l{{color:var(--teal)}}
.tier-v{{font-size:28px;font-weight:800;color:var(--ink);margin-bottom:8px;line-height:1.2}}
.tier-p{{font-size:18.5px;line-height:1.5;color:var(--muted)}}

.note-bar{{background:#E6F4F1;border-left:6px solid var(--teal);border-radius:12px;padding:20px 24px;font-size:20.5px;line-height:1.55;color:var(--ink)}}

.list-cards{{display:flex;flex-direction:column;gap:20px;margin-bottom:18px}}
.lcard{{background:#FFF;border:1.5px solid var(--line);border-radius:16px;padding:26px 28px;display:flex;gap:22px;align-items:flex-start}}
.lnum{{width:58px;height:58px;border-radius:12px;background:var(--ink);color:#5EEAD4;font-size:24px;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0}}
.lcard.alt .lnum{{background:var(--seal);color:#FFF}}
.lcard.amb .lnum{{background:var(--amber);color:#FFF}}
.lbody h3{{font-size:26px;font-weight:800;color:var(--ink);margin-bottom:8px}}
.lbody p{{font-size:20.5px;line-height:1.58;color:var(--muted)}}

.steps{{display:flex;flex-direction:column;gap:16px;margin-bottom:18px}}
.step{{background:#FFF;border:1.5px solid var(--line);border-left:7px solid var(--teal);border-radius:14px;padding:20px 24px;display:flex;gap:18px;align-items:center}}
.step:nth-child(2){{border-left-color:var(--ink)}}
.step:nth-child(3){{border-left-color:var(--seal)}}
.step:nth-child(4){{border-left-color:var(--amber)}}
.snum{{font-size:30px;font-weight:800;color:var(--teal);min-width:40px}}
.stxt h3{{font-size:24px;font-weight:800;color:var(--ink);margin-bottom:5px}}
.stxt p{{font-size:19.5px;line-height:1.5;color:var(--muted)}}

/* CTA Slide 5 */
.cta-band{{height:270px;border-radius:18px;overflow:hidden;position:relative;margin-top:16px;margin-bottom:24px}}
.cta-band img{{width:100%;height:100%;object-fit:cover;object-position:center;filter:brightness(.65) contrast(1.06)}}
.cta-band .ov{{position:absolute;inset:0;background:linear-gradient(90deg, rgba(15,23,42,.88), rgba(15,23,42,.3));display:flex;align-items:flex-end;padding:28px 32px}}
.cta-band .ov-t{{color:#FFF;font-size:38px;font-weight:800;line-height:1.2}}
.cta-panel{{background:var(--ink);color:#F8FAFC;border-radius:20px;padding:34px 36px;display:flex;flex-direction:column;gap:16px;position:relative;overflow:hidden}}
.cta-row{{display:flex;align-items:center;gap:16px;background:rgba(248,250,252,.08);border:1px solid rgba(248,250,252,.16);border-radius:12px;padding:17px 20px}}
.cta-tag{{background:var(--cyan);color:#0F172A;font-size:18px;font-weight:800;padding:6px 14px;border-radius:7px;min-width:118px;text-align:center;text-transform:uppercase}}
.cta-row:nth-child(2) .cta-tag{{background:var(--seal);color:#FFF}}
.cta-row:nth-child(3) .cta-tag{{background:#F8FAFC;color:#0F172A}}
.cta-desc{{font-size:20.5px;font-weight:600;line-height:1.4;color:#FFF}}
.cta-url{{margin-top:8px;display:flex;justify-content:space-between;align-items:center;padding-top:14px;border-top:1px solid rgba(248,250,252,.18)}}
.cta-url .u{{font-size:29px;font-weight:800;color:#5EEAD4}}
.cta-url .t{{font-size:19px;color:rgba(248,250,252,.82)}}
.echo-wrap{{position:absolute;right:-24px;bottom:-28px;opacity:.13;pointer-events:none}}
</style>
"""

en_slides = [
  # Slide 1
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body class="cover">
    <img class="cover-bg" src="{REL}/photos/shangrao-railway-container-yard-2016.jpg" alt="">
    <div class="cover-grad"></div>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">China Quality Control · 25 Dec 2026</div>
        <div class="meta"><span>Slide 1 of 5</span><span class="pill">ISO 2859-1</span></div>
      </div>
      <div class="cover-mid">
        <div class="badge-row">
          <div class="badge accent">Pre-Shipment Inspection</div>
          <div class="badge">AQL 2.5 Standard</div>
        </div>
        <h1 class="serif">Before You Wire the 70% Balance: Check AQL 2.5 First</h1>
        <p class="sub">A statistical factory inspection under ISO 2859-1 catches defects while the goods are still on the factory floor—before your container is sealed.</p>
        <div class="swipe">Swipe for the 1,000-unit AQL breakdown →</div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Standard: ISO 2859-1 / ANSI/ASQ Z1.4 Normal Inspection</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 2
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Sampling Math</div>
        <div class="meta"><span>Slide 2 of 5</span><span class="pill">2 / 5</span></div>
      </div>
      <div>
        <div class="sh-kicker">ISO 2859-1 · General Inspection Level II</div>
        <h1 class="sh serif">Real Example: 1,000-Unit Order</h1>
        <p class="lead">You don't need 100% unit-by-unit sorting to protect a shipment. Under ANSI/ASQ Z1.4 Table II-A (normal inspection), a lot of 501–1,200 units maps to Code Letter J.</p>
        <div class="hero-box">
          <div class="hero-l">Lot Size 501 – 1,200 · Level II · Code Letter J</div>
          <div class="hero-v">80 Random Units Inspected</div>
          <div class="hero-sub">Pulled strictly at random across finished, export-packed cartons before loading.</div>
        </div>
        <div class="three-up">
          <div class="tier">
            <div class="tier-l">Critical · AQL 0</div>
            <div class="tier-v">0 Allowed</div>
            <div class="tier-p">Safety hazard, sharp edge, wrong voltage, or compliance failure. 1 unit fails the lot.</div>
          </div>
          <div class="tier major">
            <div class="tier-l">Major · AQL 2.5</div>
            <div class="tier-v">Ac 5 / Re 6</div>
            <div class="tier-p">Functional flaw or clear spec defect. 5 or fewer passes; 6 or more rejects the lot.</div>
          </div>
          <div class="tier minor">
            <div class="tier-l">Minor · AQL 4.0</div>
            <div class="tier-v">Ac 7 / Re 8</div>
            <div class="tier-p">Small cosmetic scuff or label mark that does not impair product function.</div>
          </div>
        </div>
        <div class="note-bar"><strong>Key rule:</strong> If the sample hits 6 Major defects, the lot fails—and the factory must sort and rework before you release final payment.</div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Source: ISO 2859-1 / ANSI/ASQ Z1.4 Table II-A (verified 25 Dec 2026)</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 3
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Common Traps</div>
        <div class="meta"><span>Slide 3 of 5</span><span class="pill">3 / 5</span></div>
      </div>
      <div>
        <div class="sh-kicker">Where Inspections Go Wrong</div>
        <h1 class="sh serif">3 Mistakes That Void Your QC</h1>
        <p class="lead">Even when buyers book a pre-shipment inspection, these three shortcuts let defective cargo reach the port.</p>
        <div class="list-cards">
          <div class="lcard">
            <div class="lnum">01</div>
            <div class="lbody">
              <h3>Inspecting Before 80% Is Export-Packed</h3>
              <p>Checking unpacked units mid-production misses late-shift defects and packaging errors. Standard PSI requires 100% produced and at least 80% packed.</p>
            </div>
          </div>
          <div class="lcard alt">
            <div class="lnum">02</div>
            <div class="lbody">
              <h3>Letting the Factory Choose the Cartons</h3>
              <p>Never inspect boxes pre-staged in a showroom. The inspector must draw cartons randomly from the top, middle, and bottom of the entire lot.</p>
            </div>
          </div>
          <div class="lcard amb">
            <div class="lnum">03</div>
            <div class="lbody">
              <h3>Wiring the 70% Balance Before the Pass Report</h3>
              <p>Once final funds clear and the container gates in at the port, your leverage for fast, free factory rework is effectively gone.</p>
            </div>
          </div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">On-the-ground China sourcing &amp; pre-shipment quality control</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 4
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Buyer Playbook</div>
        <div class="meta"><span>Slide 4 of 5</span><span class="pill">4 / 5</span></div>
      </div>
      <div>
        <div class="sh-kicker">Contract Clauses That Work</div>
        <h1 class="sh serif">4 Rules to Put in Your PO Today</h1>
        <p class="lead">Lock quality standards into your purchase order before paying the 30% deposit so there is zero debate at loading:</p>
        <div class="steps">
          <div class="step">
            <div class="snum">1</div>
            <div class="stxt">
              <h3>State Exact AQL Limits in Writing</h3>
              <p>Name ISO 2859-1 Level II with Critical 0, Major 2.5, and Minor 4.0 directly on the proforma invoice and PO.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">2</div>
            <div class="stxt">
              <h3>Sign and Seal a Golden Sample</h3>
              <p>Give both the factory and your inspector an identical approved reference unit so quality is measured objectively.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">3</div>
            <div class="stxt">
              <h3>Tie the 70% Balance to a Written Pass</h3>
              <p>Make a signed pre-shipment inspection pass report a formal condition for final wire transfer and vessel booking.</p>
            </div>
          </div>
          <div class="step">
            <div class="snum">4</div>
            <div class="stxt">
              <h3>Keep a 5–7 Day Rework Buffer</h3>
              <p>Schedule PSI one week before port gate-in so failed lots can be sorted and re-inspected without rolling your vessel.</p>
            </div>
          </div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Practical China procurement &amp; export risk control</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 5
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Next Step</div>
        <div class="meta"><span>Slide 5 of 5</span><span class="pill">5 / 5</span></div>
      </div>
      <div>
        <div class="cta-band">
          <img src="{REL}/photos/shangrao-railway-container-yard-2016.jpg" alt="">
          <div class="ov"><div class="ov-t serif">Inspect at the Factory. Ship With Certainty.</div></div>
        </div>
        <div class="cta-panel">
          <div class="cta-row">
            <div class="cta-tag">Save</div>
            <div class="cta-desc">Keep this AQL 2.5 reference ready for your next China purchase order.</div>
          </div>
          <div class="cta-row">
            <div class="cta-tag">Share</div>
            <div class="cta-desc">Send to your procurement manager or supplier team before final loading.</div>
          </div>
          <div class="cta-row">
            <div class="cta-tag">Comment / DM</div>
            <div class="cta-desc">Drop your product category and loading port for on-the-ground QC support.</div>
          </div>
          <div class="cta-url">
            <div class="t">China Sourcing · Inspection · Export Logistics</div>
            <div class="u">linkwinco.com</div>
          </div>
          <div class="echo-wrap">{echo(210)}</div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Photo: Shangrao Railway Container Yard, Jiangxi (N509FZ · CC BY-SA 4.0)</div>
        </div>
      </div>
    </div>
  </body></html>""",
]

for idx, html in enumerate(fa_slides, 1):
    hp = os.path.join(OUT_FA, f"slide-{idx}.html")
    jp = os.path.join(OUT_FA, f"2026-12-25-cny-2027-cutoff-fa-{idx}.jpg")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    renderer.render(hp, jp, mode="feed", quality=92, strict=True)

for idx, html in enumerate(en_slides, 1):
    hp = os.path.join(OUT_EN, f"slide-{idx}.html")
    jp = os.path.join(OUT_EN, f"2026-12-25-aql25-psi-en-{idx}.jpg")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    renderer.render(hp, jp, mode="feed", quality=92, strict=True)

print("ALL 10 SLIDES RENDERED CLEANLY!")
