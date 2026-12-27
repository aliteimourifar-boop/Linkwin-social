#!/usr/bin/env python3
"""2026-12-27 shared-topic carousels, @linkwinco_fa and @linkwinco_en.
Topic: 20ft, 40ft or 40ft High Cube — internal size, door opening, volume and payload.
Art direction: Plum Limestone Spec.
"""
import os, sys

ROOT = "/workspace/Linkwin-social"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo
import render as renderer

BASE = os.path.join(ROOT, "posts/2026-12-27")
REL = "../../../.."

def css(lang):
    fa = lang == "fa"
    family = "'LWVazir','LWInter',sans-serif" if fa else "'LWInter',sans-serif"
    head = "'LWVazir',sans-serif" if fa else "'Playfair Display','LWInter',serif"
    return f"""
<link rel="stylesheet" href="{REL}/brand/brand.css">
<link rel="stylesheet" href="{REL}/brand/fonts.css">
<style>
{MARK_CSS}
:root {{
  --bg:#EBE1D2; --paper:#F8F3EA; --plum:#2B2332; --plum2:#403448;
  --copper:#B5683C; --copper-d:#8C4A2C; --ink:#261E24; --muted:#655850;
  --line:rgba(43,35,50,.16); --soft:#E4D7C6; --cream:#F6F0E6;
}}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1350px; overflow:hidden; }}
body {{
  background:var(--bg); color:var(--ink); font-family:{family};
  position:relative; letter-spacing:0;
}}
body::before {{
  content:''; position:absolute; inset:0 0 auto 0; height:8px;
  background:linear-gradient(90deg, var(--copper) 0 28%, var(--plum) 28% 100%);
}}
.lat {{ direction:ltr; unicode-bidi:isolate; font-family:'LWInter',sans-serif; }}
.wrap {{
  position:relative; width:1080px; height:1350px;
  padding:52px 60px 40px; display:flex; flex-direction:column;
}}
.topbar {{
  display:flex; justify-content:space-between; align-items:center;
  border-bottom:1.5px solid var(--line); padding-bottom:16px;
}}
.ktag {{ display:inline-flex; align-items:center; gap:10px; font-size:20px; font-weight:700; color:var(--plum); }}
.ktag::before {{ content:''; width:10px; height:10px; background:var(--copper); display:inline-block; }}
.meta {{ display:flex; align-items:center; gap:12px; font-size:18px; font-weight:600; color:var(--muted); }}
.pill {{
  background:var(--plum); color:var(--cream); padding:5px 14px;
  font-size:17px; font-weight:700; letter-spacing:0;
}}
.foot {{
  margin-top:auto; display:flex; justify-content:space-between; align-items:center;
  border-top:1.5px solid var(--line); padding-top:16px; gap:18px;
}}
.foot-meta {{ direction:ltr; text-align:{"right" if fa else "left"}; }}
.foot-meta .url {{ font-size:21px; font-weight:700; color:var(--plum); font-family:'LWInter',sans-serif; }}
.foot-meta .src {{ font-size:15px; color:var(--muted); margin-top:3px; line-height:1.35; max-width:560px; }}
h1 {{ font-family:{head}; font-weight:{"900" if fa else "700"}; letter-spacing:0; color:var(--plum); }}
.cover-copy {{ padding-top:36px; }}
.kicker {{
  display:inline-block; color:var(--copper-d); font-size:20px; font-weight:800;
  margin-bottom:14px;
}}
.cover h1 {{ font-size:{"58px" if fa else "62px"}; line-height:{"1.32" if fa else "1.12"}; }}
.cover .sub {{
  margin-top:16px; font-size:26px; line-height:1.55; font-weight:500; color:#3d3338; max-width:940px;
}}
.photo {{
  position:relative; margin-top:28px; height:430px; overflow:hidden; background:#1b1620;
}}
.photo img {{ width:100%; height:100%; object-fit:cover; object-position:center 62%; display:block; filter:saturate(.92) contrast(1.04); }}
.photo .shade {{
  position:absolute; inset:auto 0 0 0; height:46%;
  background:linear-gradient(to top, rgba(27,22,32,.78), rgba(27,22,32,0));
}}
.tiles {{
  display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px; margin-top:16px;
}}
.tile {{ background:var(--paper); border-top:4px solid var(--copper); padding:16px 18px 14px; }}
.tile.mid {{ border-top-color:var(--plum2); }}
.tile.hc {{ border-top-color:var(--plum); }}
.tile .nm {{ font-size:18px; font-weight:700; color:var(--muted); }}
.tile .vl {{ font-family:{head}; font-size:46px; font-weight:{"900" if fa else "700"}; color:var(--plum); line-height:1.05; margin-top:4px; }}
.tile .un {{ font-size:18px; font-weight:600; color:var(--copper-d); margin-top:2px; }}
.sh {{ font-family:{head}; font-size:{"46px" if fa else "48px"}; font-weight:{"900" if fa else "700"}; line-height:{"1.3" if fa else "1.12"}; color:var(--plum); }}
.lead {{ margin-top:12px; font-size:23px; line-height:1.55; color:#43383c; }}
.main {{ padding-top:28px; flex:1; display:flex; flex-direction:column; }}
table {{ width:100%; border-collapse:collapse; margin-top:22px; background:var(--paper); }}
th, td {{ padding:15px 16px; text-align:center; font-size:24px; border-bottom:1px solid var(--line); }}
th {{ background:var(--plum); color:var(--cream); font-weight:800; font-size:22px; }}
td.lab {{ text-align:{"right" if fa else "left"}; font-weight:700; color:var(--plum); font-size:21px; width:30%; }}
td.num {{ font-weight:800; font-variant-numeric:tabular-nums; color:var(--ink); }}
tr:nth-child(even) td {{ background:#f3ebdf; }}
.note {{
  margin-top:18px; background:var(--paper); border-{"right" if fa else "left"}:5px solid var(--copper);
  padding:16px 20px; font-size:21px; line-height:1.55; color:#3b3236;
}}
.cols {{ display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-top:22px; }}
.card {{ background:var(--paper); padding:22px 22px 20px; position:relative; }}
.card .ix {{ font-family:{head}; font-size:28px; font-weight:{"900" if fa else "700"}; color:var(--copper); }}
.card h2 {{ font-size:26px; font-weight:800; color:var(--plum); margin:6px 0 8px; line-height:1.35; }}
.card p {{ font-size:21px; line-height:1.55; color:#43383c; }}
.bigrow {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px; margin-top:22px; }}
.stat {{ background:var(--plum); color:var(--cream); padding:20px 18px 18px; min-height:210px; }}
.stat .nm {{ font-size:18px; font-weight:700; opacity:.82; }}
.stat .vl {{ font-family:{head}; font-size:52px; font-weight:{"900" if fa else "700"}; line-height:1.05; margin-top:10px; }}
.stat .un {{ margin-top:6px; font-size:18px; color:#e7c2aa; font-weight:600; }}
.stat .sm {{ margin-top:12px; font-size:18px; line-height:1.45; opacity:.92; }}
.checks {{ margin-top:18px; display:flex; flex-direction:column; gap:12px; }}
.check {{
  display:flex; gap:16px; align-items:flex-start; background:var(--paper);
  padding:16px 18px; border-{"right" if fa else "left"}:5px solid var(--plum);
}}
.check .n {{
  flex:none; width:42px; height:42px; background:var(--plum); color:var(--cream);
  display:flex; align-items:center; justify-content:center; font-weight:800; font-size:22px;
}}
.check p {{ font-size:22px; line-height:1.5; color:#32282c; padding-top:4px; }}
.cta-band {{ position:relative; height:280px; overflow:hidden; margin-top:8px; }}
.cta-band img {{ width:100%; height:100%; object-fit:cover; object-position:center 60%; display:block; }}
.cta-band .ov {{
  position:absolute; inset:0; background:linear-gradient(to top, rgba(27,22,32,.82), rgba(27,22,32,.28));
  display:flex; align-items:flex-end; padding:28px 32px;
}}
.cta-band .ov-t {{ color:#fff; font-family:{head}; font-size:{"40px" if fa else "42px"}; font-weight:{"900" if fa else "700"}; line-height:1.3; }}
.cta-panel {{
  position:relative; overflow:hidden; background:var(--plum); color:var(--cream);
  margin-top:16px; padding:22px 24px 20px;
}}
.cta-row {{
  display:flex; align-items:center; gap:16px; background:rgba(246,240,230,.08);
  border:1px solid rgba(246,240,230,.14); padding:14px 16px; margin-bottom:12px;
}}
.cta-tag {{
  flex:none; background:var(--copper); color:#fff; font-weight:800; font-size:20px;
  padding:8px 14px; min-width:148px; text-align:center;
}}
.cta-desc {{ font-size:22px; line-height:1.45; }}
.cta-url {{ display:flex; justify-content:space-between; align-items:baseline; margin-top:8px; gap:16px; }}
.cta-url .t {{ font-size:20px; opacity:.86; }}
.cta-url .u {{ font-family:'LWInter',sans-serif; font-size:30px; font-weight:800; color:#f0c7a8; direction:ltr; }}

.recap {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:12px; margin:4px 0 16px; }}
.recap div {{ border:1px solid rgba(246,240,230,.16); padding:14px 16px 12px; }}
.recap .nm {{ font-size:17px; opacity:.8; font-weight:700; }}
.recap .vl {{ font-size:34px; font-weight:800; margin-top:4px; color:#f0c7a8; }}
.recap .un {{ font-size:16px; opacity:.82; margin-top:2px; }}
.lw-sig {{ --lw-sig-h:52px; --lw-ink:#2B2332; --lw-seal:#AC3E33; }}
.kicker {{ letter-spacing:0; text-transform:none; }}
body.cover .kicker {{ letter-spacing:0; }}
[dir=ltr] .kicker {{ letter-spacing:.14em; text-transform:uppercase; }}
.main {{ justify-content:flex-start; }}
body.s2 table {{ margin-top:28px; }}
body.s2 th, body.s2 td {{ padding:22px 16px; font-size:26px; }}
body.s2 td.lab {{ font-size:23px; }}
body.s2 .note {{ margin-top:26px; padding:22px 24px; font-size:22px; }}
body.s3 .bigrow {{ margin-top:28px; }}
body.s3 .stat {{ min-height:250px; padding:26px 22px 22px; }}
body.s3 .stat .vl {{ font-size:64px; }}
body.s3 .cols {{ margin-top:20px; }}
body.s3 .card {{ padding:28px 26px 26px; min-height:250px; }}
body.s3 .card p {{ font-size:22px; }}
body.s3 .note {{ margin-top:20px; padding:22px 24px; }}
body.s4 .cols {{ margin-top:26px; }}
body.s4 .card {{ min-height:210px; padding:26px 24px; }}
body.s4 .checks {{ margin-top:22px; gap:14px; }}
body.s4 .check {{ padding:20px 20px; }}
body.s4 .check p {{ font-size:23px; }}
body.s5 .cta-band {{ height:340px; }}
body.s5 .cta-panel {{ padding:28px 28px 26px; }}
body.s5 .cta-row {{ padding:24px 20px; margin-bottom:16px; }}
body.s5 .cta-desc {{ font-size:24px; }}

</style>
"""

def topbar(lang, section, n):
    if lang == "fa":
        return f'''<div class="topbar">
          <div class="ktag">{section}</div>
          <div class="meta"><span>اسلاید {n} از ۵</span><span class="pill">۲۰ فوت · ۴۰ فوت · های‌کیوب</span></div>
        </div>'''
    return f'''<div class="topbar">
          <div class="ktag">{section}</div>
          <div class="meta"><span>Slide {n} of 5</span><span class="pill">20ft · 40ft · 40HC</span></div>
        </div>'''

def foot(lang, src):
    if lang == "fa":
        return f'''<div class="foot">
          {signature()}
          <div class="foot-meta"><div class="url">linkwinco.com</div><div class="src">{src}</div></div>
        </div>'''
    return f'''<div class="foot">
          {signature()}
          <div class="foot-meta"><div class="url">linkwinco.com</div><div class="src">{src}</div></div>
        </div>'''

SRC_FA_PHOTO = "عکس: ترمینال کانتینری بندر یانگشان شانگهای (Gmbsfd · CC BY-SA 4.0)"
SRC_EN_PHOTO = "Photo: Yangshan Port container terminal, Shanghai (Gmbsfd · CC BY-SA 4.0)"
SRC_FA_SPEC = "منبع: مشخصات کانتینر خشک مرسک؛ مقایسه با هاپاگ-لوید (۲۷ دسامبر ۲۰۲۶)"
SRC_EN_SPEC = "Source: Maersk dry-container specifications; checked against Hapag-Lloyd (27 Dec 2026)"

def page(lang, body, cls=""):
    direction = "rtl" if lang == "fa" else "ltr"
    return f'''<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8">{css(lang)}</head>
<body class="{cls}"><div class="wrap">{body}</div></body></html>'''

def slides(lang):
    if lang == "fa":
        s1 = f'''
        <div class="topbar">
          <div class="ktag">راهنمای انتخاب کانتینر · ۶ دی ۱۴۰۵</div>
          <div class="meta"><span>اسلاید ۱ از ۵</span></div>
        </div>
        <div class="cover-copy">
          <div class="kicker">ابعاد داخلی، دهانه در و بار مفید</div>
          <h1>۲۰ فوت، ۴۰ فوت یا<br>۴۰ فوت های‌کیوب؟</h1>
          <p class="sub">حجم اسمی، فضایی نیست که همیشه می‌توانید بارگیری کنید. قبل از رزرو، ابعاد داخلی، دهانه در و حداکثر بار مفید را کنار هم بگذارید.</p>
        </div>
        <div class="photo"><img src="cover-photo.jpg" alt=""><div class="shade"></div></div>
        <div class="tiles">
          <div class="tile"><div class="nm">۲۰ فوت استاندارد</div><div class="vl">۳۳</div><div class="un">متر مکعب حجم داخلی</div></div>
          <div class="tile mid"><div class="nm">۴۰ فوت استاندارد</div><div class="vl">۶۷</div><div class="un">متر مکعب حجم داخلی</div></div>
          <div class="tile hc"><div class="nm">۴۰ فوت های‌کیوب</div><div class="vl">۷۶</div><div class="un">متر مکعب حجم داخلی</div></div>
        </div>
        {foot(lang, SRC_FA_PHOTO)}
        '''
        s2 = f'''
        {topbar(lang, "جدول مشخصات", "۲")}
        <div class="main">
          <div class="sh">سه کانتینر خشک، یک نگاه</div>
          <p class="lead">اعداد زیر مشخصات منتشرشده مرسک برای کانتینر خشک فولادی است. ابعاد بر حسب میلی‌متر است.</p>
          <table>
            <thead><tr><th>مشخصه</th><th>۲۰ فوت</th><th>۴۰ فوت</th><th>۴۰ فوت های‌کیوب</th></tr></thead>
            <tbody>
              <tr><td class="lab">طول داخلی</td><td class="num">۵٬۸۹۶</td><td class="num">۱۲٬۰۳۲</td><td class="num">۱۲٬۰۳۲</td></tr>
              <tr><td class="lab">عرض داخلی</td><td class="num">۲٬۳۵۰</td><td class="num">۲٬۳۵۰</td><td class="num">۲٬۳۵۰</td></tr>
              <tr><td class="lab">ارتفاع داخلی</td><td class="num">۲٬۳۹۳</td><td class="num">۲٬۳۹۳</td><td class="num">۲٬۶۹۷</td></tr>
              <tr><td class="lab">عرض دهانه در</td><td class="num">۲٬۳۵۰</td><td class="num">۲٬۳۴۰</td><td class="num">۲٬۳۴۰</td></tr>
              <tr><td class="lab">ارتفاع دهانه در</td><td class="num">۲٬۲۷۴</td><td class="num">۲٬۲۷۴</td><td class="num">۲٬۵۷۷</td></tr>
              <tr><td class="lab">حجم داخلی (متر مکعب)</td><td class="num">۳۳</td><td class="num">۶۷</td><td class="num">۷۶</td></tr>
              <tr><td class="lab">حداکثر بار مفید (کیلوگرم)</td><td class="num">۲۸٬۲۰۰</td><td class="num">۲۸٬۸۰۰</td><td class="num">۲۸٬۶۲۰</td></tr>
            </tbody>
          </table>
          <div class="note">ناوگان‌ها کمی فرق دارند. در مشخصات نمونه هاپاگ-لوید، حجم‌ها ۳۳٫۲، ۶۷٫۷ و ۷۶٫۳ متر مکعب است و خود هاپاگ-لوید می‌گوید این اعداد نمونه‌اند، چون ساخت کارخانه‌ها یکی نیست. ملاک بارگیری، وزن نوشته‌شده روی درِ همان کانتینر است.</div>
        </div>
        {foot(lang, SRC_FA_SPEC)}
        '''
        s3 = f'''
        {topbar(lang, "حجم در برابر وزن", "۳")}
        <div class="main">
          <div class="sh">حجم دو برابر، وزن تقریباً ثابت</div>
          <p class="lead">۴۰ فوت تقریباً دو برابر ۲۰ فوت حجم دارد، اما سقف بار مفیدش فقط کمی بالاتر است.</p>
          <div class="bigrow">
            <div class="stat"><div class="nm">۲۰ فوت</div><div class="vl">۳۳</div><div class="un">متر مکعب</div><div class="sm">بار مفید تا ۲۸٬۲۰۰ کیلوگرم</div></div>
            <div class="stat"><div class="nm">۴۰ فوت</div><div class="vl">۶۷</div><div class="un">متر مکعب</div><div class="sm">بار مفید تا ۲۸٬۸۰۰ کیلوگرم</div></div>
            <div class="stat"><div class="nm">۴۰ فوت های‌کیوب</div><div class="vl">۷۶</div><div class="un">متر مکعب</div><div class="sm">بار مفید تا ۲۸٬۶۲۰ کیلوگرم</div></div>
          </div>
          <div class="cols">
            <div class="card"><div class="ix">۰۱</div><h2>کالای سنگین و متراکم</h2><p>سنگ، فلز و کالای فشرده معمولاً زودتر به سقف وزن می‌رسند تا به سقف حجم. در این حالت ۴۰ فوت فضای خالی بیشتری می‌گذارد، بدون آنکه بار مفید خیلی بیشتری بدهد.</p></div>
            <div class="card"><div class="ix">۰۲</div><h2>کالای سبک و حجیم</h2><p>های‌کیوب همان طول ۴۰ فوت را دارد و حدود ۳۰ سانتی‌متر بلندتر است: ارتفاع داخلی ۲٬۶۹۷ در برابر ۲٬۳۹۳ میلی‌متر. برای کارتن سبک، همین ارتفاع اضافه حجم را به ۷۶ متر مکعب می‌رساند.</p></div>
          </div>
          <div class="note">بار مفید های‌کیوب ۲۸٬۶۲۰ کیلوگرم است؛ کمی کمتر از ۴۰ فوت استاندارد، چون وزن خود کانتینر بیشتر است.</div>
        </div>
        {foot(lang, SRC_FA_SPEC)}
        '''
        s4 = f'''
        {topbar(lang, "دهانه در و کنترل قبل از رزرو", "۴")}
        <div class="main">
          <div class="sh">دهانه در، کوتاه‌تر از ارتفاع داخل است</div>
          <p class="lead">جعبه یا پالت بلند باید از دهانه در عبور کند، نه اینکه فقط داخل کانتینر جا شود.</p>
          <div class="cols">
            <div class="card"><div class="ix">۲۰ / ۴۰</div><h2>استاندارد</h2><p>ارتفاع داخلی ۲٬۳۹۳ میلی‌متر است، اما ارتفاع دهانه در ۲٬۲۷۴ میلی‌متر. اختلاف حدود ۱۲ سانتی‌متر است.</p></div>
            <div class="card"><div class="ix">۴۰ HC</div><h2>های‌کیوب</h2><p>ارتفاع داخلی ۲٬۶۹۷ میلی‌متر است و ارتفاع دهانه در ۲٬۵۷۷ میلی‌متر. عرض دهانه درِ ۴۰ فوت هم ۲٬۳۴۰ میلی‌متر است؛ کمی کمتر از عرض داخلی ۲٬۳۵۰.</p></div>
          </div>
          <div class="checks">
            <div class="check"><div class="n">۱</div><p>نوع تجهیزات را در رزرو دقیق بنویسید: ۲۰ فوت، ۴۰ فوت یا ۴۰ فوت های‌کیوب.</p></div>
            <div class="check"><div class="n">۲</div><p>ابعاد بسته‌بندی، ارتفاع پالت و وزن کل را با دهانه در و بار مفید مقایسه کنید.</p></div>
            <div class="check"><div class="n">۳</div><p>وزن خالی و حداکثر وزن ناخالص را از پلاک درِ همان کانتینری که تحویل می‌گیرید بخوانید.</p></div>
            <div class="check"><div class="n">۴</div><p>حجم اسمی را ظرفیت قابل استفاده فرض نکنید؛ پالت، مهار بار و فاصله تا در، فضا می‌گیرند.</p></div>
          </div>
          <div class="note door-note-fa">اگر ارتفاع بار به دهانه در نزدیک است، قبل از بارگیری ارتفاع پالت به‌اضافه کالا را با ارتفاع دهانه در همان نوع کانتینر مقایسه کنید.</div>
        </div>
        {foot(lang, SRC_FA_SPEC)}
        '''
        s5 = f'''
        {topbar(lang, "جمع‌بندی و اقدام", "۵")}
        <div class="main">
          <div class="cta-band">
            <img src="cover-photo.jpg" alt="">
            <div class="ov"><div class="ov-t">قبل از رزرو، نوع کانتینر را با ابعاد و وزن واقعی بار تطبیق دهید</div></div>
          </div>
          <div class="cta-panel">
            {echo("left")}
            <div class="recap">
              <div><div class="nm">۲۰ فوت</div><div class="vl">۳۳</div><div class="un">متر مکعب<br>بار مفید ۲۸٬۲۰۰ کیلوگرم</div></div>
              <div><div class="nm">۴۰ فوت</div><div class="vl">۶۷</div><div class="un">متر مکعب<br>بار مفید ۲۸٬۸۰۰ کیلوگرم</div></div>
              <div><div class="nm">۴۰ فوت های‌کیوب</div><div class="vl">۷۶</div><div class="un">متر مکعب<br>بار مفید ۲۸٬۶۲۰ کیلوگرم</div></div>
            </div>
            <div class="cta-row"><div class="cta-tag">سیو کنید</div><div class="cta-desc">برای سفارش بعدی از چین، این جدول را نگه دارید.</div></div>
            <div class="cta-row"><div class="cta-tag">بفرستید</div><div class="cta-desc">برای همکار خرید یا مسئول حمل ارسال کنید.</div></div>
            <div class="cta-row"><div class="cta-tag">دایرکت</div><div class="cta-desc">نوع کالا، حجم تقریبی و وزن کل را بنویسید تا نوع کانتینر را با هم بررسی کنیم.</div></div>
            <div class="cta-url"><div class="t">خرید، بازرسی کالا و حمل از چین</div><div class="u">linkwinco.com</div></div>
          </div>
        </div>
        {foot(lang, SRC_FA_PHOTO)}
        '''
        return [s1, s2, s3, s4, s5]

    s1 = f'''
        <div class="topbar">
          <div class="ktag">Container selection guide · 27 Dec 2026</div>
          <div class="meta"><span>Slide 1 of 5</span></div>
        </div>
        <div class="cover-copy">
          <div class="kicker">Internal size, door opening and payload</div>
          <h1>20ft, 40ft or<br>40ft High Cube?</h1>
          <p class="sub">Nominal volume is not always the space you can load. Before you book, set the internal dimensions, the door opening and the maximum payload side by side.</p>
        </div>
        <div class="photo"><img src="cover-photo.jpg" alt=""><div class="shade"></div></div>
        <div class="tiles">
          <div class="tile"><div class="nm">20ft standard</div><div class="vl">33</div><div class="un">m³ internal volume</div></div>
          <div class="tile mid"><div class="nm">40ft standard</div><div class="vl">67</div><div class="un">m³ internal volume</div></div>
          <div class="tile hc"><div class="nm">40ft high cube</div><div class="vl">76</div><div class="un">m³ internal volume</div></div>
        </div>
        {foot(lang, SRC_EN_PHOTO)}
    '''
    s2 = f'''
        {topbar(lang, "Specification table", "2")}
        <div class="main">
          <div class="sh">Three dry containers, one view</div>
          <p class="lead">Figures below are Maersk’s published specifications for steel dry containers. Dimensions are in millimetres.</p>
          <table>
            <thead><tr><th>Specification</th><th>20ft</th><th>40ft</th><th>40ft High Cube</th></tr></thead>
            <tbody>
              <tr><td class="lab">Internal length</td><td class="num">5,896</td><td class="num">12,032</td><td class="num">12,032</td></tr>
              <tr><td class="lab">Internal width</td><td class="num">2,350</td><td class="num">2,350</td><td class="num">2,350</td></tr>
              <tr><td class="lab">Internal height</td><td class="num">2,393</td><td class="num">2,393</td><td class="num">2,697</td></tr>
              <tr><td class="lab">Door opening width</td><td class="num">2,350</td><td class="num">2,340</td><td class="num">2,340</td></tr>
              <tr><td class="lab">Door opening height</td><td class="num">2,274</td><td class="num">2,274</td><td class="num">2,577</td></tr>
              <tr><td class="lab">Internal volume (m³)</td><td class="num">33</td><td class="num">67</td><td class="num">76</td></tr>
              <tr><td class="lab">Maximum payload (kg)</td><td class="num">28,200</td><td class="num">28,800</td><td class="num">28,620</td></tr>
            </tbody>
          </table>
          <div class="note">Fleets differ slightly. Hapag-Lloyd’s example capacities are 33.2, 67.7 and 76.3 m³, and Hapag-Lloyd notes that its figures are examples because containers vary by manufacturer. Load to the weights marked on the door of the box you actually receive.</div>
        </div>
        {foot(lang, SRC_EN_SPEC)}
    '''
    s3 = f'''
        {topbar(lang, "Volume versus weight", "3")}
        <div class="main">
          <div class="sh">Twice the volume, almost the same payload</div>
          <p class="lead">A 40ft box holds about twice the volume of a 20ft box, but its payload ceiling is only slightly higher.</p>
          <div class="bigrow">
            <div class="stat"><div class="nm">20ft standard</div><div class="vl">33</div><div class="un">cubic metres</div><div class="sm">Payload up to 28,200 kg</div></div>
            <div class="stat"><div class="nm">40ft standard</div><div class="vl">67</div><div class="un">cubic metres</div><div class="sm">Payload up to 28,800 kg</div></div>
            <div class="stat"><div class="nm">40ft high cube</div><div class="vl">76</div><div class="un">cubic metres</div><div class="sm">Payload up to 28,620 kg</div></div>
          </div>
          <div class="cols">
            <div class="card"><div class="ix">01</div><h2>Dense, heavy cargo</h2><p>Stone, metal and tightly packed goods usually reach the weight limit before the volume limit. A 40ft box then leaves more empty space without adding much payload.</p></div>
            <div class="card"><div class="ix">02</div><h2>Light, bulky cargo</h2><p>A high cube has the same length as a 40ft standard and is about 30 cm taller inside: 2,697 mm versus 2,393 mm. For light cartons, that extra height lifts the volume to 76 m³.</p></div>
          </div>
          <div class="note">High-cube payload is 28,620 kg, slightly below the 40ft standard, because the container itself weighs more.</div>
        </div>
        {foot(lang, SRC_EN_SPEC)}
    '''
    s4 = f'''
        {topbar(lang, "Door opening and booking checks", "4")}
        <div class="main">
          <div class="sh">The door is shorter than the inside height</div>
          <p class="lead">A tall crate or pallet has to pass through the door, not merely fit inside the box.</p>
          <div class="cols">
            <div class="card"><div class="ix">20 / 40</div><h2>Standard height</h2><p>Internal height is 2,393 mm, but the door opening is 2,274 mm high. The difference is about 12 cm.</p></div>
            <div class="card"><div class="ix">40 HC</div><h2>High cube</h2><p>Internal height is 2,697 mm and the door opening is 2,577 mm. On a 40ft box the door is also 2,340 mm wide, slightly narrower than the 2,350 mm internal width.</p></div>
          </div>
          <div class="checks">
            <div class="check"><div class="n">1</div><p>Write the equipment type on the booking: 20ft, 40ft or 40ft high cube.</p></div>
            <div class="check"><div class="n">2</div><p>Compare packed dimensions, pallet height and total weight with the door opening and the payload.</p></div>
            <div class="check"><div class="n">3</div><p>Read the tare and maximum gross weight from the door plate of the container you actually receive.</p></div>
            <div class="check"><div class="n">4</div><p>Do not treat nominal volume as usable capacity. Pallets, dunnage and door clearance take space.</p></div>
          </div>
          <div class="note door-note-en">If the cargo is close to the door height, compare pallet height plus goods with the door opening of that container type before loading.</div>
        </div>
        {foot(lang, SRC_EN_SPEC)}
    '''
    s5 = f'''
        {topbar(lang, "Summary and next step", "5")}
        <div class="main">
          <div class="cta-band">
            <img src="cover-photo.jpg" alt="">
            <div class="ov"><div class="ov-t">Before you book, match the container to the real size and weight of the cargo</div></div>
          </div>
          <div class="cta-panel">
            {echo("right")}
            <div class="recap">
              <div><div class="nm">20ft standard</div><div class="vl">33</div><div class="un">m³ · payload 28,200 kg</div></div>
              <div><div class="nm">40ft standard</div><div class="vl">67</div><div class="un">m³ · payload 28,800 kg</div></div>
              <div><div class="nm">40ft high cube</div><div class="vl">76</div><div class="un">m³ · payload 28,620 kg</div></div>
            </div>
            <div class="cta-row"><div class="cta-tag">Save</div><div class="cta-desc">Keep this table for your next order from China.</div></div>
            <div class="cta-row"><div class="cta-tag">Share</div><div class="cta-desc">Send it to your sourcing or freight colleague.</div></div>
            <div class="cta-row"><div class="cta-tag">DM</div><div class="cta-desc">Send the product, approximate volume and total weight, and we will check the container type with you.</div></div>
            <div class="cta-url"><div class="t">Sourcing, inspection and freight from China</div><div class="u">linkwinco.com</div></div>
          </div>
        </div>
        {foot(lang, SRC_EN_PHOTO)}
    '''
    return [s1, s2, s3, s4, s5]

def build(lang):
    out = os.path.join(BASE, lang, "carousel")
    os.makedirs(out, exist_ok=True)
    slug = "container-sizes"
    for i, body in enumerate(slides(lang), 1):
        cls = "cover" if i == 1 else f"s{i}"
        html = page(lang, body, cls)
        hp = os.path.join(out, f"slide-{i}.html")
        jp = os.path.join(out, f"2026-12-27-{slug}-{lang}-{i}.jpg")
        with open(hp, "w", encoding="utf-8") as f:
            f.write(html)
        renderer.render(hp, jp, mode="feed", quality=92, strict=True)

if __name__ == "__main__":
    build("fa")
    build("en")
    print("done")
