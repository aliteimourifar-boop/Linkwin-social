"""LinkWin @linkwinco Persian carousel, 14 Dec 2026 — دموراژ و دیتنشن (demurrage vs detention): where is the container?

CREATIVE BRIEF
Concept "Container Lane": a bright daylight editorial layout built on a real photograph of an empty-container depot
  (Leixões, TrainLearnGrow, CC BY-SA 4.0). Slide 1 = a fresh-sky page; the depot photo sits as a wide rounded band
  across the upper half with two location "pins" (inside terminal / outside terminal); the RTL hook sits below on
  the sky. Inner slides = sky page with a slim photo rail, a two-lane comparison (inside vs outside the terminal),
  an import timeline drawn as a horizontal lane with two clocks, and cause chips + tip. Slide 5 = CTA with the photo
  band returning and the integrated LinkWin signature.
  Distinct from 11 Dec "Index Tape" (bone, photo band dissolving), 12 Dec "Reclaimer Strata" (stone, bottom photo),
  13 Dec "Ink Desk" (dark petrol full-bleed).
Palette: sky #DCEAF3, deep harbour blue #123A5A, container rust #D4603A, lane green #2E8B6E, ink #14202B, white card #FFFFFF.
Type: Vazirmatn 400/600/800/900.
Logo: tools/linkwin_mark.py signature in the footer grid, seal in harbour blue on light (integrated, no badge).

FACTS (sources fetched 14 Dec 2026, posts/2026-12-14/sources/)
- Demurrage: charge for use of the container within the terminal beyond free time; Detention: outside the terminal or
  depot, beyond free time; Free time: period offered free of charge; merged D&D exists. (FIATA Best Practice Guide)
- Import demurrage time: discharge from vessel until gate-out of the full container; import detention time: gate-out of
  the full container until gate-in of the empty container at the restoration point. Export detention: empty pick-up
  until gate-in of the full container; export demurrage: gate-in of the full container until loaded on board. (FIATA)
- Charges per container per day beyond free time; tier-based, per-day charge rises with each tier; causes include
  missing/incorrect documentation, customs clearance problems, cargo inspection. (Maersk)
- Free days depend on location, carrier, equipment; import demurrage may start during unloading, after unloading or on
  vessel arrival. (DHL page unreachable today — not relied on.)
- Hapag-Lloyd: demurrage varies from port to port and terminal to terminal, often increases with the length of the period;
  have D&D charges and free time clearly stated in the quote. (Hapag-Lloyd)
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE = "2026-12-14"
OUT = os.path.join(ROOT, "posts", DATE, "carousel")
TPL = os.path.join(ROOT, "templates")
PHOTO = "../photos/container-depot-leixoes-trainlearngrow.jpg"
PD = "۰۱۲۳۴۵۶۷۸۹"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;background:#DCEAF3;color:#14202B;font-family:'Vazirmatn',sans-serif;direction:rtl;
  -webkit-font-smoothing:antialiased}
.lat{unicode-bidi:isolate;direction:ltr;display:inline-block}
.cr{white-space:nowrap;font-size:16px}
.mast{position:absolute;left:72px;right:72px;top:58px;display:flex;justify-content:space-between;align-items:center;
  font-size:24px;font-weight:600;color:#123A5A;z-index:4}
.mast .d{font-weight:400;color:#3E5A70}
.mast .ln{position:absolute;left:0;right:0;bottom:-16px;height:3px;background:linear-gradient(90deg,#2E8B6E 0 50%,#D4603A 50% 100%);border-radius:2px}
.foot{position:absolute;left:72px;right:72px;bottom:50px;display:flex;justify-content:space-between;align-items:flex-end;
  padding-top:22px;border-top:2px solid rgba(18,58,90,.18);z-index:4}
.foot .src{font-size:19px;line-height:1.55;color:#3E5A70;max-width:640px;text-align:right}
.foot .end{display:flex;flex-direction:row-reverse;align-items:center;gap:26px}
.foot .url{font-size:24px;font-weight:700;color:#123A5A;direction:ltr}
.eyebrow{display:inline-flex;align-items:center;gap:14px;font-size:26px;font-weight:700;color:#fff;background:#123A5A;
  padding:6px 20px 9px;border-radius:999px}
h2{font-weight:900;font-size:60px;line-height:1.32;margin-top:20px;color:#123A5A;letter-spacing:0}
.body{position:absolute;left:72px;right:72px;top:150px;z-index:2}
""" + MARK_CSS

def page(body, extra=""):
    return f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../brand/fonts.css"><style>{CSS}{extra}</style></head><body>{body}</body></html>"""

SIG = '<div style="--lw-seal:#123A5A;--lw-ink:#123A5A;--lw-sig-h:54px">' + signature() + '</div>'

def mast(i):
    return f'<div class="mast"><span>راهنمای واردات از چین · هزینه کانتینر</span><span class="d">۲۳ آذر ۱۴۰۵&ensp;·&ensp;{PD[i]} / ۵</span><i class="ln"></i></div>'

def foot(src):
    return f'<div class="foot"><div class="src">{src}</div><div class="end"><span class="url">linkwinco.com</span>{SIG}</div></div>'

# ---------------- slide 1 ----------------
s1_css = """
.band{position:absolute;left:72px;right:72px;top:140px;height:560px;border-radius:28px;overflow:hidden;
  box-shadow:0 24px 50px rgba(18,58,90,.22)}
.band img{width:100%;height:100%;object-fit:cover;object-position:50% 55%}
.pin{position:absolute;display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.94);border-radius:999px;
  padding:10px 22px 12px;font-size:26px;font-weight:700;color:#123A5A;box-shadow:0 6px 18px rgba(0,0,0,.18)}
.pin i{width:18px;height:18px;border-radius:50%;display:block}
.pin.a{right:36px;top:36px}.pin.a i{background:#D4603A}
.pin.b{left:36px;bottom:36px}.pin.b i{background:#2E8B6E}
.block{position:absolute;right:72px;left:72px;top:750px;z-index:2}
.tag{display:inline-block;font-size:26px;font-weight:700;color:#fff;background:#D4603A;padding:6px 20px 9px;border-radius:999px}
h1{font-weight:900;font-size:80px;line-height:1.32;margin-top:26px;color:#123A5A;letter-spacing:0}
h1 em{font-style:normal;color:#D4603A}
.sub{margin-top:22px;font-size:29px;line-height:1.6;color:#2C4658;max-width:900px}
"""
s1 = f"""{mast(1)}
<div class="band"><img src="{PHOTO}">
  <div class="pin a"><i></i>داخل ترمینال: دموراژ</div>
  <div class="pin b"><i></i>بیرون از ترمینال: دیتنشن</div>
</div>
<div class="block">
  <div class="tag">دموراژ و دیتنشن · <span class="lat">Demurrage &amp; Detention</span></div>
  <h1>کانتینرتان در بندر مانده؟<br>می‌دانید <em>دموراژ</em> با <em>دیتنشن</em><br>چه فرقی دارد؟</h1>
  <p class="sub">هر دو هزینه تأخیر کانتینرند؛ فرقشان فقط در این است که کانتینر آن روزها کجا بوده است.</p>
</div>
{foot('<span class="cr">عکس: دپوی کانتینر، <span class="lat">TrainLearnGrow</span> · <span class="lat">CC BY-SA ۴.۰</span> · ویکی‌مدیا کامنز</span>')}"""

# ---------------- slide 2 ----------------
s2_css = """
.lanes{margin-top:40px;display:grid;grid-template-columns:1fr 1fr;gap:28px}
.lane{background:#fff;border-radius:24px;padding:34px 32px 36px;box-shadow:0 12px 30px rgba(18,58,90,.10);position:relative;overflow:hidden}
.lane:before{content:"";position:absolute;top:0;right:0;left:0;height:12px}
.lane.dm:before{background:#D4603A}.lane.dt:before{background:#2E8B6E}
.lane .en{font-size:22px;color:#5C7486;direction:ltr;text-align:right;font-weight:600;margin-top:6px}
.lane h3{font-size:52px;font-weight:900;margin-top:4px}
.lane.dm h3{color:#D4603A}.lane.dt h3{color:#2E8B6E}
.lane .where{display:inline-block;margin-top:18px;font-size:26px;font-weight:700;color:#123A5A;background:#DCEAF3;border-radius:10px;padding:4px 16px 7px}
.lane p{margin-top:18px;font-size:28px;line-height:1.65;color:#233544}
.free{margin-top:30px;background:#123A5A;color:#fff;border-radius:22px;padding:28px 34px;display:flex;gap:26px;align-items:center}
.free b{font-size:34px;font-weight:800;white-space:nowrap;color:#F4C9B8}
.free span{font-size:27px;line-height:1.6}
"""
s2 = f"""{mast(2)}
<div class="body">
  <div class="eyebrow">۱ · تعریف‌ها</div>
  <h2>کانتینر کجاست؟<br>جواب، نام هزینه را تعیین می‌کند</h2>
  <div class="lanes">
    <div class="lane dm"><div class="en">Demurrage</div><h3>دموراژ</h3>
      <div class="where">داخل ترمینال یا دپو</div>
      <p>هزینه‌ای که صاحب کالا برای ماندن کانتینر داخل ترمینال، پس از پایان زمان رایگان، می‌پردازد.</p></div>
    <div class="lane dt"><div class="en">Detention</div><h3>دیتنشن</h3>
      <div class="where">بیرون از ترمینال یا دپو</div>
      <p>هزینه‌ای که صاحب کالا برای ماندن کانتینر بیرون از ترمینال، پس از پایان زمان رایگان، می‌پردازد.</p></div>
  </div>
  <div class="free"><b>زمان رایگان</b><span>مدتی که خط کشتیرانی بدون هزینه در اختیار صاحب کالا می‌گذارد؛ پس از آن دموراژ و دیتنشن حساب می‌شود. بعضی خطوط هر دو را در یک دوره مشترک حساب می‌کنند.</span></div>
</div>
{foot('منبع: راهنمای بهترین رویه‌های فیاتا درباره دموراژ و دیتنشن (تعریف‌ها)')}"""

# ---------------- slide 3 ----------------
s3_css = """
.tl{margin-top:44px;background:#fff;border-radius:26px;padding:40px 40px 34px;box-shadow:0 12px 30px rgba(18,58,90,.10)}
.tl h3{font-size:32px;font-weight:800;color:#123A5A;margin-bottom:30px}
.track{position:relative;height:250px}
.bar{position:absolute;top:104px;height:22px;border-radius:11px}
.bar.dm{right:0;width:48%;background:#D4603A}
.bar.dt{right:48%;width:52%;background:#2E8B6E}
.node{position:absolute;top:92px;width:46px;height:46px;border-radius:50%;background:#fff;border:7px solid #123A5A}
.n1{right:-6px}.n2{right:calc(48% - 23px)}.n3{left:-6px}
.lab{position:absolute;top:0;width:280px;font-size:26px;font-weight:700;color:#123A5A;line-height:1.4;text-align:center}
.l1{right:-110px;width:260px}.l2{right:calc(48% - 140px)}.l3{left:-110px;width:260px}
.per{position:absolute;top:160px;font-size:30px;font-weight:800;text-align:center}
.per small{display:block;font-size:23px;font-weight:500;color:#3E5A70;margin-top:4px}
.p1{right:0;width:48%;color:#D4603A}.p2{right:48%;width:52%;color:#2E8B6E}
.exp{margin-top:30px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.exp div{border-radius:20px;padding:24px 28px;background:rgba(255,255,255,.7);border:2px dashed rgba(18,58,90,.25)}
.exp b{display:block;font-size:28px;color:#123A5A;margin-bottom:8px}
.exp span{font-size:25px;line-height:1.6;color:#233544}
"""
s3 = f"""{mast(3)}
<div class="body">
  <div class="eyebrow">۲ · زمان‌بندی در واردات</div>
  <h2>اول دموراژ، بعد دیتنشن</h2>
  <div class="tl">
    <h3>از تخلیه کانتینر تا برگشت کانتینر خالی</h3>
    <div class="track">
      <div class="bar dm"></div><div class="bar dt"></div>
      <div class="node n1"></div><div class="node n2"></div><div class="node n3"></div>
      <div class="lab l1">تخلیه کانتینر<br>از کشتی</div>
      <div class="lab l2">خروج کانتینر پر<br>از ترمینال</div>
      <div class="lab l3">برگشت کانتینر خالی<br>به محل تعیین‌شده</div>
      <div class="per p1">زمان دموراژ<small>کانتینر داخل ترمینال است</small></div>
      <div class="per p2">زمان دیتنشن<small>کانتینر بیرون از ترمینال است</small></div>
    </div>
  </div>
  <div class="exp">
    <div><b>در صادرات: دیتنشن</b><span>از تحویل گرفتن کانتینر خالی تا ورود کانتینر پر به ترمینال.</span></div>
    <div><b>در صادرات: دموراژ</b><span>از ورود کانتینر پر به ترمینال تا بارگیری آن روی کشتی.</span></div>
  </div>
</div>
{foot('منبع: راهنمای بهترین رویه‌های فیاتا درباره دموراژ و دیتنشن (زمان دموراژ و دیتنشن در واردات و صادرات)')}"""

# ---------------- slide 4 ----------------
s4_css = """
.calc{margin-top:36px;background:#123A5A;color:#fff;border-radius:24px;padding:30px 36px;display:flex;align-items:center;gap:26px}
.calc .k{font-size:30px;font-weight:800;color:#F4C9B8;white-space:nowrap}
.calc .v{font-size:29px;line-height:1.55}
.chips{margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.chip{background:#fff;border-radius:18px;padding:22px 26px;font-size:27px;line-height:1.55;color:#233544;box-shadow:0 8px 22px rgba(18,58,90,.08)}
.chip b{display:block;font-size:28px;color:#D4603A;margin-bottom:4px}
.tip{margin-top:26px;border-right:10px solid #2E8B6E;background:#EAF4EE;border-radius:16px;padding:24px 30px;font-size:29px;line-height:1.6;color:#14202B}
.tip b{color:#2E8B6E}
"""
s4 = f"""{mast(4)}
<div class="body">
  <div class="eyebrow">۳ · چرا هزینه بالا می‌رود</div>
  <h2>هر روز اضافه، گران‌تر از روز قبل</h2>
  <div class="calc"><div class="k">محاسبه</div><div class="v">برای هر کانتینر و برای هر روز پس از پایان زمان رایگان؛ دموراژ و دیتنشن جداگانه.</div></div>
  <div class="chips">
    <div class="chip"><b>نرخ پلکانی</b>با رسیدن به هر پله، هزینه روزانه بیشتر می‌شود و جمع آن می‌تواند سنگین شود.</div>
    <div class="chip"><b>تفاوت بندر و ترمینال</b>دموراژ از بندری به بندر و از ترمینالی به ترمینال دیگر فرق می‌کند.</div>
    <div class="chip"><b>مدارک ناقص یا اشتباه</b>یکی از علت‌های رایج تأخیر و ایجاد این هزینه‌هاست.</div>
    <div class="chip"><b>ترخیص و بازرسی</b>مشکل در ترخیص گمرکی یا بازرسی کالا هم می‌تواند کانتینر را نگه دارد.</div>
  </div>
  <div class="tip"><b>نکته کاربردی:</b> پیش از رزرو، تعداد روزهای رایگان و نرخ دموراژ و دیتنشن را در پیشنهاد حمل به‌روشنی بخواهید و مدارک ترخیص را پیش از رسیدن کشتی آماده کنید.</div>
</div>
{foot('منابع: مرسک، «مدیریت هزینه‌های دموراژ و دیتنشن»؛ هاپاگ-لوید، «دیتنشن و دموراژ چیست؟»')}"""

# ---------------- slide 5 ----------------
s5_css = """
.band5{position:absolute;left:0;right:0;top:0;height:300px;overflow:hidden}
.band5 img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.band5:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(220,234,243,0) 40%,#DCEAF3 100%)}
.mast{top:326px}
.body{top:420px}
.kicker{font-size:27px;font-weight:700;color:#D4603A}
h2.big{font-size:64px}
.cta{margin-top:36px;display:flex;flex-direction:column;gap:18px}
.c{display:flex;align-items:center;gap:26px;background:#fff;border-radius:20px;padding:20px 28px;box-shadow:0 8px 22px rgba(18,58,90,.08)}
.c b{flex:none;width:150px;text-align:center;font-size:32px;font-weight:900;color:#fff;background:#123A5A;border-radius:14px;padding:8px 0 12px}
.c:nth-child(2) b{background:#D4603A}.c:nth-child(3) b{background:#2E8B6E}
.c span{font-size:31px;font-weight:600;color:#14202B;line-height:1.45}
.urlbig{margin-top:40px;font-size:54px;font-weight:900;color:#123A5A;direction:ltr;text-align:right}
"""
s5 = f"""<div class="band5"><img src="{PHOTO}"></div>
{echo("left", "-150px", "-150px")}
{mast(5)}
<div class="body">
  <div class="kicker">برای محموله بعدی نگه دارید</div>
  <h2 class="big">قبل از رسیدن کشتی،<br>روزهای رایگان را بدانید</h2>
  <div class="cta">
    <div class="c"><b>ذخیره</b><span>این راهنما را برای محموله بعدی ذخیره کنید</span></div>
    <div class="c"><b>ارسال</b><span>برای همکار یا ترخیص‌کارتان بفرستید</span></div>
    <div class="c"><b>دایرکت</b><span>نام بندر مقصد را در دایرکت بنویسید تا شرایط را با هم بررسی کنیم</span></div>
  </div>
  <div class="urlbig">linkwinco.com</div>
</div>
<div class="foot"><div class="src">لینک‌وین تریدینگ · تأمین و حمل کالا از چین</div><div class="end">{SIG}</div></div>"""

SLIDES = [(s1, s1_css), (s2, s2_css), (s3, s3_css), (s4, s4_css), (s5, s5_css)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rc = 0
    for i, (b, css) in enumerate(SLIDES, 1):
        tpl = os.path.join(TPL, f"{DATE}-fa-demurrage-{i}.html")
        open(tpl, "w", encoding="utf-8").write(page(b, css))
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl,
                            os.path.join(OUT, f"{DATE}-demurrage-detention-fa-{i}.jpg"), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
