#!/usr/bin/env python3
"""Build 2026-12-24 Persian (@linkwinco_fa) and English (@linkwinco_en) carousels."""
import os, sys

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo
import render as renderer

OUT_FA = os.path.join(ROOT, "posts/2026-12-24/fa/carousel")
OUT_EN = os.path.join(ROOT, "posts/2026-12-24/en/carousel")
os.makedirs(OUT_FA, exist_ok=True)
os.makedirs(OUT_EN, exist_ok=True)

# Resolve relative paths from posts/2026-12-24/{fa,en}/carousel/ -> ../../../../
REL = "../../../.."

FA_CSS = f"""
<link rel="stylesheet" href="{REL}/brand/brand.css">
<style>
{MARK_CSS}
:root{{
  --bg:#F6F2EA; --navy:#102338; --teal:#1E4D6B; --seal:#AC3E33;
  --sand:#E8E0D2; --ink:#132436; --muted:#546577; --line:rgba(16,35,56,.13);
  --lw-seal:#AC3E33; --lw-ink:rgba(16,35,56,.88); --lw-sig-h:54px;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:var(--bg);color:var(--ink);font-family:'LWVazir','LWInter',sans-serif;position:relative;letter-spacing:0}}
.ltr{{direction:ltr;unicode-bidi:isolate;font-family:'LWInter',sans-serif}}
.wrap{{position:relative;z-index:2;height:100%;padding:64px 72px 52px;display:flex;flex-direction:column}}
.topbar{{display:flex;justify-content:space-between;align-items:center;padding-bottom:22px;border-bottom:1px solid var(--line)}}
.tag{{font-size:21px;font-weight:800;color:var(--seal);display:flex;align-items:center;gap:10px}}
.tag .dot{{width:10px;height:10px;border-radius:50%;background:var(--seal);display:inline-block}}
.meta{{font-size:20px;font-weight:600;color:var(--muted);display:flex;align-items:center;gap:16px}}
.pill-num{{background:var(--navy);color:#F6F2EA;padding:6px 16px;border-radius:999px;font-size:19px;font-weight:800}}
.foot{{margin-top:auto;padding-top:24px;border-top:1px solid var(--line);display:flex;justify-content:space-between;align-items:center}}
.foot-r{{display:flex;flex-direction:column;gap:4px}}
.url{{font-family:'LWInter',sans-serif;font-size:22px;font-weight:700;color:var(--navy);direction:ltr;letter-spacing:.03em}}
.src{{font-size:16px;color:var(--muted);font-weight:600}}

/* Slide 1 cover */
body.cover{{background:var(--navy);color:#F6F2EA;--lw-ink:rgba(246,242,234,.92);--lw-seal:#D9584A}}
.cover-bg{{position:absolute;inset:0;z-index:0}}
.cover-bg img{{width:100%;height:100%;object-fit:cover;object-position:50% 42%;filter:saturate(.82) contrast(1.06) brightness(.72)}}
.cover-scrim{{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(16,35,56,.62) 0%,rgba(16,35,56,.42) 34%,rgba(16,35,56,.88) 70%,rgba(12,26,42,.97) 100%)}}
body.cover .topbar{{border-bottom-color:rgba(246,242,234,.2)}}
body.cover .tag{{color:#F3A683}}
body.cover .tag .dot{{background:#D9584A}}
body.cover .meta{{color:rgba(246,242,234,.82)}}
body.cover .pill-num{{background:#AC3E33;color:#fff}}
.cover-main{{margin-top:auto;margin-bottom:44px}}
.cover-kicker{{display:inline-block;background:rgba(172,62,51,.92);color:#fff;padding:10px 22px;border-radius:10px;font-size:22px;font-weight:800;margin-bottom:26px}}
.cover-h1{{font-size:66px;font-weight:900;line-height:1.34;color:#FFFFFF;margin-bottom:26px}}
.cover-sub{{font-size:28px;font-weight:600;line-height:1.68;color:rgba(246,242,234,.9);max-width:900px}}
.cover-chips{{display:flex;gap:14px;margin-top:34px;flex-wrap:wrap}}
.chip{{background:rgba(246,242,234,.13);border:1px solid rgba(246,242,234,.26);color:#F6F2EA;padding:10px 20px;border-radius:12px;font-size:21px;font-weight:700}}
body.cover .foot{{border-top-color:rgba(246,242,234,.2)}}
body.cover .url{{color:#F6F2EA}}
body.cover .src{{color:rgba(246,242,234,.72)}}

/* Interior slides */
.step-row{{display:flex;align-items:center;gap:18px;margin-top:34px;margin-bottom:18px}}
.step-badge{{width:64px;height:64px;border-radius:16px;background:var(--navy);color:#F6F2EA;font-size:32px;font-weight:900;display:flex;align-items:center;justify-content:center;flex:none}}
.step-badge.teal{{background:var(--teal)}}
.step-badge.seal{{background:var(--seal)}}
.step-en{{font-family:'LWInter',sans-serif;font-size:22px;font-weight:700;color:var(--teal);direction:ltr;unicode-bidi:isolate}}
h1.sh{{font-size:52px;font-weight:900;line-height:1.34;color:var(--navy);margin-bottom:22px}}
.lead{{font-size:26px;font-weight:600;line-height:1.68;color:#273B4E;margin-bottom:28px}}
.cards{{display:flex;flex-direction:column;gap:18px}}
.card{{background:#FFFFFF;border:1px solid var(--line);border-radius:20px;padding:24px 28px;box-shadow:0 6px 20px rgba(16,35,56,.05)}}
.card-h{{font-size:23px;font-weight:800;color:var(--navy);margin-bottom:10px;display:flex;align-items:center;gap:12px}}
.card-h .bar{{width:8px;height:24px;border-radius:4px;background:var(--teal);display:inline-block}}
.card-h .bar.seal{{background:var(--seal)}}
.card p{{font-size:23px;font-weight:600;line-height:1.68;color:#32475B}}
.warn-box{{margin-top:22px;background:#FDF1EE;border:1.5px solid rgba(172,62,51,.35);border-radius:20px;padding:22px 26px}}
.warn-t{{font-size:21px;font-weight:900;color:var(--seal);margin-bottom:8px}}
.warn-box p{{font-size:22px;font-weight:600;line-height:1.65;color:#47221E}}

/* Slide 5 comparison + CTA */
.top-photo{{height:220px;border-radius:22px;overflow:hidden;position:relative;margin-top:26px;margin-bottom:26px}}
.top-photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 45%;filter:saturate(.85) brightness(.75)}}
.top-photo-ov{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(16,35,56,.88),rgba(16,35,56,.45));display:flex;align-items:center;padding:0 34px}}
.top-photo-ov h2{{font-size:40px;font-weight:900;color:#fff;line-height:1.35}}
.tbl{{width:100%;border-collapse:separate;border-spacing:0 10px;margin-bottom:22px}}
.tbl th{{font-size:19px;font-weight:800;color:var(--muted);text-align:right;padding:4px 16px}}
.tbl td{{background:#fff;padding:16px 16px;font-size:20px;font-weight:700;color:var(--navy);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
.tbl td:first-child{{border-right:1px solid var(--line);border-radius:0 14px 14px 0;font-weight:900;color:var(--teal)}}
.tbl td:last-child{{border-left:1px solid var(--line);border-radius:14px 0 0 14px}}
.cta-box{{background:var(--navy);color:#F6F2EA;border-radius:24px;padding:28px 32px;position:relative;overflow:hidden}}
.cta-h{{font-size:28px;font-weight:900;color:#fff;margin-bottom:14px;position:relative;z-index:2}}
.cta-list{{display:flex;flex-direction:column;gap:10px;position:relative;z-index:2}}
.cta-item{{font-size:22px;font-weight:600;line-height:1.55;color:rgba(246,242,234,.92)}}
.cta-item b{{color:#F3A683;font-weight:800}}
</style>
"""

fa_slides = [
  # Slide 1
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body class="cover">
    <div class="cover-bg"><img src="{REL}/photos/beilun-phase4-dock-2015.jpg" alt=""></div>
    <div class="cover-scrim"></div>
    <div class="wrap">
      <div class="topbar">
        <div class="tag"><span class="dot"></span>راهنمای اسناد حمل دریایی</div>
        <div class="meta"><span>۳ دی ۱۴۰۵</span><span class="pill-num">۱ / ۵</span></div>
      </div>
      <div class="cover-main">
        <div class="cover-kicker">سؤال مهم واردکنندگان از چین</div>
        <h1 class="cover-h1">وقتی بارتان از چین حرکت کرد، بارنامه اورجینال بگیرید، تلکس ریلیز یا <span class="ltr">Sea Waybill</span>؟</h1>
        <p class="cover-sub">انتخاب اشتباه نوع بارنامه می‌تواند بار شما را هفته‌ها در بندر مقصد معطل کند، هزینه دموراژ بتراشد یا کنترل مالکیت کالا را از دستتان بگیرد.</p>
        <div class="cover-chips">
          <span class="chip ltr">Original B/L</span>
          <span class="chip ltr">Telex Release</span>
          <span class="chip ltr">Sea Waybill</span>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r" style="align-items:flex-end">
          <div class="url">linkwinco.com</div>
          <div class="src">اسلاید بعدی را ورق بزنید ←</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 2
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="tag"><span class="dot"></span>راهنمای اسناد حمل دریایی</div>
        <div class="meta"><span>اسلاید ۲ از ۵</span><span class="pill-num">۲ / ۵</span></div>
      </div>
      <div class="step-row">
        <div class="step-badge">۱</div>
        <div class="step-en">Original Bill of Lading (Original B/L)</div>
      </div>
      <h1 class="sh">بارنامه اورجینال: سند مالکیت فیزیکی کالا</h1>
      <p class="lead">طبق استاندارد کشتیرانی بین‌المللی، بارنامه دریایی سه نقش اصلی دارد: قرارداد حمل، رسید تحویل کالا به خط کشتیرانی، و سند مالکیت (<span class="ltr">Document of Title</span>).</p>
      <div class="cards">
        <div class="card">
          <div class="card-h"><span class="bar"></span>نحوه ترخیص در بندر مقصد</div>
          <p>برای تحویل گرفتن کانتینر در بندر مقصد، باید حداقل یک نسخه کاغذی اصل بارنامه (معمولاً از ۳ نسخه صادرشده) به نماینده خط کشتیرانی تحویل داده شود.</p>
        </div>
        <div class="card">
          <div class="card-h"><span class="bar"></span>چه زمانی بهترین انتخاب است؟</div>
          <p>در خریدهای با اعتبار اسنادی (<span class="ltr">L/C</span>)، معامله با فروشنده جدید، یا زمانی که قرار است مالکیت کالا در طول مسیر دریایی منتقل شود.</p>
        </div>
      </div>
      <div class="warn-box">
        <div class="warn-t">نکته عملی برای خریداران از چین</div>
        <p>اگر نسخه کاغذی با پیک بین‌المللی دیر به دستتان برسد، ترخیص متوقف می‌شود و کانتینر وارد هزینه دموراژ بندری خواهد شد.</p>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r" style="align-items:flex-end">
          <div class="url">linkwinco.com</div>
          <div class="src">منبع: راهنمای اسناد حمل Maersk</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 3
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="tag"><span class="dot"></span>راهنمای اسناد حمل دریایی</div>
        <div class="meta"><span>اسلاید ۳ از ۵</span><span class="pill-num">۳ / ۵</span></div>
      </div>
      <div class="step-row">
        <div class="step-badge teal">۲</div>
        <div class="step-en">Telex Release / Surrender B/L</div>
      </div>
      <h1 class="sh">تلکس ریلیز: تحویل سریع بدون پست کاغذی</h1>
      <p class="lead">تلکس ریلیز به معنی آزادسازی الکترونیکی بار است؛ یعنی دیگر نیازی نیست نسخه کاغذی بارنامه را با پست از چین به مقصد بفرستید.</p>
      <div class="cards">
        <div class="card">
          <div class="card-h"><span class="bar"></span>فرآیند کار چگونه است؟</div>
          <p>پس از تسویه نهایی با کارخانه یا فروشنده، فرستنده نسخه اصل بارنامه را در بندر مبدأ (چین) به خط کشتیرانی پس می‌دهد (<span class="ltr">Surrender</span>) و دفتر مبدأ به دفتر مقصد اجازه تحویل بار را ارسال می‌کند.</p>
        </div>
        <div class="card">
          <div class="card-h"><span class="bar"></span>چرا بین واردکنندگان بسیار محبوب است؟</div>
          <p>برای مسیرهای دریایی کوتاه‌تر و خریدهای حواله‌ای (<span class="ltr">T/T</span>)، هزینه و زمان ارسال پیک حذف می‌شود و ریسک گم‌شدن بارنامه کاغذی از بین می‌رود.</p>
        </div>
      </div>
      <div class="warn-box">
        <div class="warn-t">قبل از حرکت کشتی هماهنگ کنید</div>
        <p>بیشتر خطوط کشتیرانی برای صدور تلکس ریلیز کارمزد مشخصی می‌گیرند؛ این هزینه و شرط آن را پیش از تسویه در پیش‌فاکتور مکتوب کنید.</p>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r" style="align-items:flex-end">
          <div class="url">linkwinco.com</div>
          <div class="src">منبع: Maersk و راهنمای CMA CGM</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 4
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="tag"><span class="dot"></span>راهنمای اسناد حمل دریایی</div>
        <div class="meta"><span>اسلاید ۴ از ۵</span><span class="pill-num">۴ / ۵</span></div>
      </div>
      <div class="step-row">
        <div class="step-badge seal">۳</div>
        <div class="step-en">Sea Waybill (Non-Negotiable)</div>
      </div>
      <h1 class="sh">سی‌وی‌بیل: ساده‌ترین سند، فقط برای طرف‌های مطمئن</h1>
      <p class="lead">برخلاف بارنامه دریایی، <span class="ltr">Sea Waybill</span> سند مالکیت کالا نیست؛ فقط قرارداد حمل و رسید دریافت بار است و غیرقابل‌انتقال (<span class="ltr">Non-negotiable</span>) صادر می‌شود.</p>
      <div class="cards">
        <div class="card">
          <div class="card-h"><span class="bar seal"></span>سریع‌ترین تحویل در بندر مقصد</div>
          <p>هیچ نسخه کاغذی اصلی چاپ نمی‌شود؛ خط کشتیرانی پس از احراز هویت، کالا را مستقیم به گیرنده ثبت‌شده در سند (<span class="ltr">Consignee</span>) تحویل می‌دهد.</p>
        </div>
        <div class="card">
          <div class="card-h"><span class="bar seal"></span>مناسب چه معاملاتی است؟</div>
          <p>فقط برای همکاری‌های بلندمدت با اعتماد کامل، پرداخت‌های پیشاپیش کامل، یا ارسال کالا بین شعب یک شرکت. برای خرید با <span class="ltr">L/C</span> کاربرد ندارد.</p>
        </div>
      </div>
      <div class="warn-box">
        <div class="warn-t">هشدار مهم برای فروشنده و خریدار</div>
        <p>پس از صدور <span class="ltr">Sea Waybill</span>، فروشنده دیگر ابزار نگه داشتن بارنامه کاغذی برای تضمین تسویه نهایی را در دست ندارد.</p>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r" style="align-items:flex-end">
          <div class="url">linkwinco.com</div>
          <div class="src">منبع: راهنمای اسناد حمل Maersk</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 5
  f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">{FA_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="tag"><span class="dot"></span>جمع‌بندی سریع</div>
        <div class="meta"><span>اسلاید ۵ از ۵</span><span class="pill-num">۵ / ۵</span></div>
      </div>
      <div class="top-photo">
        <img src="{REL}/photos/beilun-phase4-dock-2015.jpg" alt="">
        <div class="top-photo-ov"><h2>کدام روش برای بار بعدی شما مناسب‌تر است؟</h2></div>
      </div>
      <table class="tbl">
        <thead><tr><th>نوع سند</th><th>سند مالکیت</th><th>پست کاغذی</th><th>بهترین کاربرد</th></tr></thead>
        <tbody>
          <tr><td class="ltr">Original B/L</td><td>بله</td><td>لازم است</td><td>خرید با L/C یا فروشنده جدید</td></tr>
          <tr><td class="ltr">Telex Release</td><td>پس از Surrender</td><td>لازم نیست</td><td>حواله T/T و ترخیص سریع</td></tr>
          <tr><td class="ltr">Sea Waybill</td><td>خیر</td><td>لازم نیست</td><td>شریک قدیمی و مطمئن</td></tr>
        </tbody>
      </table>
      <div class="cta-box">
        {echo("left", bottom="-150px", inset="-110px")}
        <div class="cta-h">قبل از صدور بارنامه، شرط تحویل را روشن کنید</div>
        <div class="cta-list">
          <div class="cta-item">• <b>سیو کن</b> تا برای سفارش بعدی از چین همراهت باشد.</div>
          <div class="cta-item">• <b>بفرست</b> برای همکارت یا ترخیص‌کارت.</div>
          <div class="cta-item">• اسم بندر یا کالایت را <b>کامنت یا دایرکت</b> کن تا از منبع‌یابی تا حمل و اسناد کنارت باشیم.</div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r" style="align-items:flex-end">
          <div class="url">linkwinco.com</div>
          <div class="src">لینک‌وین تریدینگ · خرید، بازرسی و حمل از چین</div>
        </div>
      </div>
    </div>
  </body></html>"""
]

EN_CSS = f"""
<link rel="stylesheet" href="{REL}/brand/brand.css">
<link rel="stylesheet" href="{REL}/brand/fonts.css">
<style>
{MARK_CSS}
:root{{
  --bg:#121720; --card:#1B2230; --paper:#F4EFE6; --seal:#AC3E33;
  --gold:#D4A15E; --muted:#9BA6B8; --line:rgba(244,239,230,.14);
  --lw-seal:#AC3E33; --lw-ink:rgba(244,239,230,.88); --lw-sig-h:54px;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:var(--bg);color:var(--paper);font-family:'LWInter',sans-serif;position:relative}}
.serif{{font-family:'Playfair Display',Georgia,serif}}
.wrap{{position:relative;z-index:2;height:100%;padding:64px 74px 52px;display:flex;flex-direction:column}}
.topbar{{display:flex;justify-content:space-between;align-items:center;padding-bottom:22px;border-bottom:1px solid var(--line)}}
.ktag{{font-size:16px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--gold)}}
.meta{{display:flex;align-items:center;gap:16px;font-size:17px;font-weight:600;color:var(--muted)}}
.pill{{background:var(--seal);color:#fff;padding:6px 15px;border-radius:999px;font-size:15px;font-weight:800;letter-spacing:.08em}}
.foot{{margin-top:auto;padding-top:24px;border-top:1px solid var(--line);display:flex;justify-content:space-between;align-items:center}}
.foot-r{{text-align:right}}
.url{{font-size:21px;font-weight:700;color:var(--paper);letter-spacing:.04em}}
.src{{font-size:15px;color:var(--muted);margin-top:4px}}

/* Slide 1 cover */
.cover-bg{{position:absolute;inset:0;z-index:0}}
.cover-bg img{{width:100%;height:100%;object-fit:cover;object-position:50% 45%;filter:saturate(.88) contrast(1.06) brightness(.72)}}
.cover-scrim{{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(14,19,28,.62) 0%,rgba(14,19,28,.38) 34%,rgba(14,19,28,.88) 68%,rgba(14,19,28,.97) 100%)}}
.cover-main{{margin-top:auto;margin-bottom:46px}}
.badge{{display:inline-block;background:var(--seal);color:#fff;padding:9px 18px;border-radius:8px;font-size:16px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;margin-bottom:26px}}
.cover-h1{{font-size:74px;font-weight:700;line-height:1.06;color:#FFFFFF;margin-bottom:26px;letter-spacing:-.01em}}
.cover-sub{{font-size:26px;font-weight:500;line-height:1.52;color:rgba(244,239,230,.9);max-width:880px}}
.stat-row{{display:flex;gap:18px;margin-top:34px}}
.stat{{background:rgba(27,34,48,.85);border:1px solid rgba(244,239,230,.22);border-radius:16px;padding:16px 24px}}
.stat-v{{font-size:28px;font-weight:800;color:var(--gold)}}
.stat-l{{font-size:15px;font-weight:600;color:rgba(244,239,230,.78);margin-top:4px;text-transform:uppercase;letter-spacing:.08em}}

/* Interior */
.sh-kicker{{margin-top:34px;font-size:16px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--gold)}}
h1.sh{{margin-top:14px;font-size:58px;font-weight:700;line-height:1.1;color:#FFFFFF;margin-bottom:22px}}
.lead{{font-size:24px;font-weight:500;line-height:1.55;color:#CBD3DF;margin-bottom:28px}}
.hero-box{{background:linear-gradient(135deg,#212B3D,#171F2D);border:1.5px solid rgba(212,161,94,.45);border-radius:22px;padding:30px 34px;margin-bottom:24px}}
.hero-dates{{font-size:50px;font-weight:800;color:#FFFFFF;letter-spacing:-.02em}}
.hero-dates span{{color:var(--gold)}}
.hero-sub{{font-size:22px;color:#CFD7E3;margin-top:12px;line-height:1.5}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:24px}}
.mini{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 24px}}
.mini-l{{font-size:14px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin-bottom:8px}}
.mini-v{{font-size:26px;font-weight:800;color:#fff;margin-bottom:6px}}
.mini-p{{font-size:18px;line-height:1.48;color:var(--muted)}}
.note-bar{{background:rgba(172,62,51,.18);border-left:5px solid var(--seal);border-radius:0 16px 16px 0;padding:20px 24px;font-size:21px;line-height:1.52;color:#F4EFE6}}

.list-cards{{display:flex;flex-direction:column;gap:18px}}
.lcard{{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px 28px;display:flex;gap:22px;align-items:flex-start}}
.lnum{{font-size:28px;font-weight:800;color:var(--gold);background:rgba(212,161,94,.12);border:1px solid rgba(212,161,94,.3);width:58px;height:58px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}}
.lbody h3{{font-size:25px;font-weight:800;color:#fff;margin-bottom:8px}}
.lbody p{{font-size:21px;line-height:1.52;color:#C8D0DD}}

.steps4{{display:flex;flex-direction:column;gap:16px}}
.step4{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px 26px;display:flex;gap:20px;align-items:center}}
.s4n{{width:48px;height:48px;border-radius:50%;background:var(--seal);color:#fff;font-size:22px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}}
.s4t{{font-size:22px;font-weight:700;color:#fff;margin-bottom:4px}}
.s4p{{font-size:19px;line-height:1.45;color:#BFC8D6}}

/* Slide 5 CTA */
.en-photo{{height:260px;border-radius:22px;overflow:hidden;position:relative;margin-top:26px;margin-bottom:28px}}
.en-photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 50%;filter:brightness(.72)}}
.en-photo-ov{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,23,32,.9),rgba(18,23,32,.35));display:flex;flex-direction:column;justify-content:center;padding:0 36px}}
.en-photo-ov span{{font-size:15px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin-bottom:10px}}
.en-photo-ov h2{{font-size:46px;font-weight:700;color:#fff;line-height:1.12}}
.cta-panel{{background:var(--card);border:1px solid rgba(212,161,94,.3);border-radius:24px;padding:32px 34px;position:relative;overflow:hidden}}
.cta-row{{display:flex;align-items:flex-start;gap:16px;margin-bottom:18px;position:relative;z-index:2}}
.cta-row:last-child{{margin-bottom:0}}
.cta-tag{{background:var(--seal);color:#fff;font-size:14px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:7px 14px;border-radius:8px;flex:none;margin-top:3px}}
.cta-row p{{font-size:23px;line-height:1.48;color:#EEF1F6;font-weight:600}}
</style>
"""

en_slides = [
  # Slide 1
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="cover-bg"><img src="{REL}/photos/ningbo-zhenhai-port-dusk.jpg" alt=""></div>
    <div class="cover-scrim"></div>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">China Sourcing &amp; Logistics</div>
        <div class="meta"><span>24 Dec 2026</span><span class="pill">1 / 5</span></div>
      </div>
      <div class="cover-main">
        <div class="badge">Q1 2027 Planning Alert</div>
        <h1 class="cover-h1 serif">6 Weeks to Chinese New Year 2027: Is Your Shipment Locked In?</h1>
        <p class="cover-sub">China's official 2027 Spring Festival holiday runs 5–13 February. Here is the practical cutoff checklist importers need before January space tightens.</p>
        <div class="stat-row">
          <div class="stat"><div class="stat-v">5–13 Feb</div><div class="stat-l">Official Holiday (9 Days)</div></div>
          <div class="stat"><div class="stat-v">6 Weeks</div><div class="stat-l">Lead Time From Today</div></div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Swipe for official dates &amp; action steps →</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 2
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Official 2027 Schedule</div>
        <div class="meta"><span>Slide 2 of 5</span><span class="pill">2 / 5</span></div>
      </div>
      <div class="sh-kicker">State Council Holiday Notice</div>
      <h1 class="sh serif">The Official 2027 Spring Festival Window</h1>
      <div class="hero-box">
        <div class="hero-dates"><span>5–13 Feb 2027</span> · 9 Days Off</div>
        <div class="hero-sub">Friday (Lunar New Year's Eve) through Saturday (8th day of the Lunar New Year), per the General Office of the State Council of China (Notice No. 10, 5 Nov 2026).</div>
      </div>
      <div class="grid2">
        <div class="mini">
          <div class="mini-l">Make-Up Workdays</div>
          <div class="mini-v">31 Jan &amp; 14 Feb</div>
          <div class="mini-p">Both Sundays are designated official working days in China.</div>
        </div>
        <div class="mini">
          <div class="mini-l">Factory Reality</div>
          <div class="mini-v">1–2 Weeks Earlier</div>
          <div class="mini-p">Many factories wind down production early as workers travel home, then ramp up gradually after the break.</div>
        </div>
      </div>
      <div class="note-bar"><strong>Buyer takeaway:</strong> Never schedule production completion or port gate-in for the first week of February—plan around your supplier's real last loading date.</div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">Source: General Office of the State Council (gov.cn, 5 Nov 2026)</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 3
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">January Bottlenecks</div>
        <div class="meta"><span>Slide 3 of 5</span><span class="pill">3 / 5</span></div>
      </div>
      <div class="sh-kicker">What Tightens First</div>
      <h1 class="sh serif">3 Cutoffs That Catch Importers Off Guard</h1>
      <p class="lead">Even when your goods are ready, pre-holiday congestion hits three operational gates in sequence.</p>
      <div class="list-cards">
        <div class="lcard">
          <div class="lnum">01</div>
          <div class="lbody">
            <h3>Production &amp; Pre-Shipment Inspection (PSI)</h3>
            <p>Inspection teams and factory QC staff book out fast in mid-January. Leave buffer days in case rework is required before packing.</p>
          </div>
        </div>
        <div class="lcard">
          <div class="lnum">02</div>
          <div class="lbody">
            <h3>Ocean Space, CY, SI &amp; VGM Cutoffs</h3>
            <p>Pre-holiday sailings fill early. Missing a container yard (CY), shipping instruction (SI), or VGM deadline can roll your box past the holiday.</p>
          </div>
        </div>
        <div class="lcard">
          <div class="lnum">03</div>
          <div class="lbody">
            <h3>Inland Trucking &amp; Export Customs</h3>
            <p>Domestic truckers head home ahead of official dates, tightening factory-to-port haulage and export warehouse receiving slots.</p>
          </div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">LinkWin Trading · China Sourcing &amp; Export Operations</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 4
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Action Plan</div>
        <div class="meta"><span>Slide 4 of 5</span><span class="pill">4 / 5</span></div>
      </div>
      <div class="sh-kicker">Before Year-End</div>
      <h1 class="sh serif">4 Moves to Make This Week</h1>
      <p class="lead">Locking dates in late December gives you leverage before January rush begins.</p>
      <div class="steps4">
        <div class="step4">
          <div class="s4n">1</div>
          <div><div class="s4t">Get written factory cutoff dates</div><div class="s4p">Confirm each supplier's last production day, final loading date, and post-holiday restart date in writing.</div></div>
        </div>
        <div class="step4">
          <div class="s4n">2</div>
          <div><div class="s4t">Book January freight space early</div><div class="s4p">Reserve FCL, LCL, or air allocations now rather than waiting for cargo completion.</div></div>
        </div>
        <div class="step4">
          <div class="s4n">3</div>
          <div><div class="s4t">Schedule PSI with a 5–7 day buffer</div><div class="s4p">Inspect before final balance payment so defects are fixed while lines are still active.</div></div>
        </div>
        <div class="step4">
          <div class="s4n">4</div>
          <div><div class="s4t">Queue your post-holiday Q1 order</div><div class="s4p">Finalize specs and deposits for late-February production so raw materials are ready when factories reopen.</div></div>
        </div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">LinkWin Trading · Guangzhou, China</div>
        </div>
      </div>
    </div>
  </body></html>""",

  # Slide 5
  f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{EN_CSS}</head>
  <body>
    <div class="wrap">
      <div class="topbar">
        <div class="ktag">Work With LinkWin</div>
        <div class="meta"><span>Slide 5 of 5</span><span class="pill">5 / 5</span></div>
      </div>
      <div class="en-photo">
        <img src="{REL}/photos/ningbo-zhenhai-port-dusk.jpg" alt="">
        <div class="en-photo-ov">
          <span>End-to-End China Operations</span>
          <h2 class="serif">Keep Your Q1 Shipments Moving on Time</h2>
        </div>
      </div>
      <div class="cta-panel">
        {echo("right", bottom="-150px", inset="-100px")}
        <div class="cta-row"><span class="cta-tag">Save</span><p>Save this 2027 Chinese New Year timeline for your Q1 procurement and shipping calendar.</p></div>
        <div class="cta-row"><span class="cta-tag">Share</span><p>Send this checklist to your purchasing manager, forwarder, or China supplier.</p></div>
        <div class="cta-row"><span class="cta-tag">DM Us</span><p>Comment or DM your loading port and target ship date — our team in China handles sourcing, QC inspection, and export logistics.</p></div>
      </div>
      <div class="foot">
        {signature()}
        <div class="foot-r">
          <div class="url">linkwinco.com</div>
          <div class="src">LinkWin Trading Co., Ltd. · Sourcing · QC · Freight</div>
        </div>
      </div>
    </div>
  </body></html>"""
]

for idx, html in enumerate(fa_slides, 1):
    hp = os.path.join(OUT_FA, f"slide-{idx}.html")
    jp = os.path.join(OUT_FA, f"2026-12-24-bl-telex-swb-fa-{idx}.jpg")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    renderer.render(hp, jp, mode="feed", quality=92, strict=True)

for idx, html in enumerate(en_slides, 1):
    hp = os.path.join(OUT_EN, f"slide-{idx}.html")
    jp = os.path.join(OUT_EN, f"2026-12-24-cny-2027-cutoff-en-{idx}.jpg")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    renderer.render(hp, jp, mode="feed", quality=92, strict=True)

print("ALL 10 SLIDES RENDERED SUCCESSFULLY.")
